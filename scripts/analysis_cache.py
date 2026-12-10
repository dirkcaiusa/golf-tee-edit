#!/usr/bin/env python3
"""Pin reviewed source-frame observations and remap them without re-tracking."""
import argparse
import copy
import hashlib
import json
import math
from pathlib import Path
import subprocess
from media_io import FileScope, MEDIA_INPUT, add_scope_arguments


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def fingerprint(path):
    result = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(1024 * 1024), b''):
            result.update(block)
    return result.hexdigest()


def write_json(path, data):
    with path.open('x') as output:
        json.dump(data, output, ensure_ascii=False, indent=2, allow_nan=False)


def integer(value, label, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f'{label} must be an integer >= {minimum}.')
    return value


def validate_review(review, scope):
    fps = integer(review['fps'], 'fps', 1)
    if fps > 120 or not review['sources']:
        raise ValueError('Need reviewed sources and FPS <= 120.')
    sources = copy.deepcopy(review['sources'])
    seen = set()
    for source in sources:
        path = scope.input(source['source_path'], media=True)
        source['source_path'] = str(path)
        if str(path) in seen:
            raise ValueError('Duplicate source; keep its segments in one record.')
        seen.add(str(path))
        canvas = source['canvas']
        if len(canvas) != 2 or any(type(v) is not int or v < 2 for v in canvas):
            raise ValueError('Canvas must be the upright, uncropped source display size or a proportional size.')
        previous = -1
        for segment in source['segments']:
            if len(segment) < 2:
                raise ValueError('A trace segment needs at least two reviewed consecutive frames.')
            for index, point in enumerate(segment):
                frame = integer(point['frame'], 'source frame')
                if frame <= previous or (index and frame != previous + 1):
                    raise ValueError('Source frames must increase; split gaps into separate segments.')
                previous = frame
                if point['state'] not in ('observed', 'manual_observed', 'predicted'):
                    raise ValueError('Every point needs its observed/predicted state.')
                if not isinstance(point.get('evidence'), str) or not point['evidence'].strip():
                    raise ValueError('Every point needs a review/evidence note.')
                for axis, limit in zip(('x', 'y'), canvas):
                    value = point[axis]
                    if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value < limit:
                        raise ValueError('Ball coordinates must be finite and inside the review canvas.')
    return dict(fps=fps, sources=sources)


def capture(review, scope):
    review = validate_review(review, scope)
    entries = []
    for source in review['sources']:
        path = scope.input(source['source_path'], media=True)
        before = fingerprint(path)
        info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', *MEDIA_INPUT,
            '-show_streams', '-of', 'json', str(path)]))
        packets = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', *MEDIA_INPUT,
            '-select_streams', 'v:0', '-show_packets', '-show_entries', 'packet=pts_time,flags',
            '-of', 'json', str(path)]))['packets']
        pts = sorted(float(p['pts_time']) for p in packets if 'D' not in p.get('flags', '') and float(p['pts_time']) >= 0)
        if fingerprint(path) != before:
            raise ValueError('Source changed while capturing analysis; review again.')
        if not pts or any(p['frame'] >= len(pts) for segment in source['segments'] for p in segment):
            raise ValueError('Reviewed frame is outside the source video.')
        entries.append(dict(source, sha256=before, probe=info, pts=pts))
    payload = dict(version=1, fps=review['fps'], sources=entries)
    return dict(payload, analysis_id=digest(payload))


def load_cache(path, scope):
    cache = json.loads(scope.input(path).read_text())
    payload = {k: v for k, v in cache.items() if k != 'analysis_id'}
    if cache.get('version') != 1 or digest(payload) != cache.get('analysis_id'):
        raise ValueError('Analysis cache is damaged or has an unsupported version.')
    validate_review(cache, scope)
    for source in cache['sources']:
        if fingerprint(scope.input(source['source_path'], media=True)) != source['sha256']:
            raise ValueError('Source content changed; invalidate its analysis and review again.')
    return cache


def materialize(cache, edit, scope, allow_predicted=False):
    fps = integer(edit['fps'], 'fps', 1)
    if fps != cache['fps'] or not edit['clips']:
        raise ValueError('Edit FPS must match the reviewed sources; need at least one clip.')
    sources = {s['source_path']: s for s in cache['sources']}
    traces, points, clips, cursor, canvas, ranges = [], [], [], 0, None, {}
    for clip in edit['clips']:
        path = str(scope.input(clip['source_path'], media=True))
        source = sources.get(path)
        if source is None:
            raise ValueError('Source has no pinned review; inspect it before reuse.')
        start = integer(clip['start_frame'], 'start_frame')
        end = integer(clip['end_frame_exclusive'], 'end_frame_exclusive', 1)
        if not start < end <= len(source['pts']):
            raise ValueError('Cut is outside the source video.')
        if any(start < b and a < end for a, b in ranges.get(path, [])):
            raise ValueError('Overlapping source cuts; review duplicate/replay footage.')
        ranges.setdefault(path, []).append((start, end))
        if any(abs(source['pts'][f] - f / fps) > .001 for f in range(start, end)):
            raise ValueError('Selected source PTS do not match integer CFR; use a timestamp-aware workflow.')
        canvas = canvas or source['canvas']
        if source['canvas'] != canvas:
            raise ValueError('Use the same upright review canvas for this edit.')
        for field in ('impact_frame', 'finish_frame', 'result_frame', 'completion_frame', 'reaction_end_frame'):
            if field in clip and not start <= integer(clip[field], field) < end:
                raise ValueError(f'Cut removed its {field}; review the cut before proceeding.')
        if 'impact_frame' in clip and any(clip[k] < clip['impact_frame']
                for k in ('finish_frame', 'result_frame', 'completion_frame', 'reaction_end_frame') if k in clip):
            raise ValueError('Finish/result/completion/reaction cannot precede impact.')
        if 'reaction_end_frame' in clip and any(clip[k] > clip['reaction_end_frame']
                for k in ('finish_frame', 'result_frame', 'completion_frame') if k in clip):
            raise ValueError('Reaction end cannot precede the retained finish/result/completion.')
        for segment in source['segments']:
            selected = [p for p in segment if start <= p['frame'] < end]
            if any(p['state'] == 'predicted' for p in selected) and not allow_predicted:
                raise ValueError('Predicted points require existing user authorization and --allow-predicted.')
            for point in selected:
                points.append(dict(point, source_path=path, master_frame=cursor + point['frame'] - start))
            if len(selected) >= 2:
                offset = selected[0]['frame']
                traces.append(dict(start=(cursor + offset - start) / fps,
                    end=(cursor + selected[-1]['frame'] - start + 1) / fps,
                    points=[[p['x'], p['y']] for p in selected],
                    times=[(p['frame'] - offset) / fps for p in selected]))
        clips.append(dict(clip, source_path=path, master_start_frame=cursor))
        cursor += end - start
    return dict(fps=fps, clips=clips), traces, dict(analysis_id=cache['analysis_id'],
        fps=fps, canvas=canvas, points=points, total_frames=cursor)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('capture', 'materialize'))
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--edit', type=Path)
    parser.add_argument('--allow-predicted', action='store_true')
    add_scope_arguments(parser)
    args = parser.parse_args()
    scope = FileScope(args.work_dir, args.media_root)
    output = scope.output(args.output)
    if args.action == 'capture':
        data = capture(json.loads(scope.input(args.input).read_text()), scope)
        write_json(output, data)
        print(json.dumps({'analysis_id': data['analysis_id'], 'sources': len(data['sources'])}))
    else:
        if not args.edit:
            parser.error('materialize requires --edit')
        cache = load_cache(args.input, scope)
        edit, traces, tracking = materialize(cache, json.loads(scope.input(args.edit).read_text()), scope, args.allow_predicted)
        output.mkdir()
        for name, data in [('edit.json', edit), ('traces.json', traces), ('tracking.json', tracking)]:
            write_json(output / name, data)
        print(json.dumps({'analysis_id': cache['analysis_id'], 'points_reused': len(tracking['points']), 'output': str(output)}))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f'Error: {error}')
