"""splice: new span clips laid over a clean render's own frames (a fix that redraws only the shots it changed).

    python3 source/splice.py BASE.mp4 OUT.mp4 T0:CLIP.mp4 [T0:CLIP.mp4 ..]

Each CLIP (a `final OUT --span T0 T1 --nostamp --nosubs` render) replaces BASE's frames from T0 for the clip's
length; the sound is BASE's, untouched. Every clip must start on a frame of BASE (24 fps) and fit inside it."""
import subprocess
import sys

FPS = 24
W, H = 1080, 1920


def frames(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-vf', f'scale={W}:{H}', '-'], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield b


def count(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
                          'stream=nb_read_frames', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout
    return int(out.strip())


def main(a):
    base, out, parts = a[0], a[1], []
    for x in a[2:]:
        t0, clip = x.split(':', 1)
        parts.append((int(round(float(t0) * FPS)), clip))
    parts.sort()
    nb = count(base)
    for f0, clip in parts:
        n = count(clip)
        if f0 + n > nb:
            sys.exit(f'splice: {clip} ({n} frames from {f0}) runs past the end of {base} ({nb})')
        print(f'splice: frames {f0}-{f0 + n - 1} from {clip}', flush=True)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-i', base, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264',
                            '-crf', '20', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'copy', out],
                           stdin=subprocess.PIPE)
    src = {f0: frames(clip) for f0, clip in parts}
    ends = {f0: f0 + count(clip) for f0, clip in parts}
    live = None
    for i, fb in enumerate(frames(base)):
        if i in src:
            live = i
        if live is not None and i >= ends[live]:
            live = None
        enc.stdin.write(next(src[live]) if live is not None else fb)
    enc.stdin.close()
    enc.wait()
    print(f'splice: {out}', flush=True)
    return enc.returncode


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
