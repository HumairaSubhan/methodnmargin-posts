"""v3: music = Piano Beat (Option C), looped, -21 dB. Mix Epidemic Sound SFX + music bed onto a rendered reel. usage: python3 mix.py <pricing|debt>
expects sfx/<name>/<key>.mp3 for every key used in out2/<name>-sfx.json"""
import sys, json, subprocess, os
name = sys.argv[1]
ev = json.load(open(f'out5/{name}-sfx.json'))  # v5: voiceover on top, SFX+music very light (owner 14 Dec)  # v4: longer music bed, new premium SFX keys, no impact
SFX_EXTRA = -16; MUSIC_DB = -34
ev = [[k,t,(MUSIC_DB if k=='music' else db + SFX_EXTRA)] for k,t,db in ev]
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'out5/{name}-video.mp4']))
# per-sound prep: trim leading silence, keep length, fade tail
LEAD = {'whoosh': 0.6, 'swoosh': 0.7, 'airy': 0.35, 'confirm': 0.3}
PREP = {'airy': 'atrim=0:0.95,afade=t=out:st=0.7:d=0.25',
        'bubble': 'silenceremove=start_periods=1:start_threshold=-40dB,atrim=0:0.24',
        'swoosh': 'atrim=0:1.6,afade=t=out:st=1.2:d=0.4',
        'slide': 'silenceremove=start_periods=1:start_threshold=-40dB,atrim=0:0.26',
        'tick': 'atrim=0:2.0,afade=t=out:st=1.7:d=0.3',
        'confirm': 'silenceremove=start_periods=1:start_threshold=-40dB,atrim=0:2.0,afade=t=out:st=1.4:d=0.6',
        'click': 'silenceremove=start_periods=1:start_threshold=-38dB,atrim=0:0.18,afade=t=out:st=0.13:d=0.05',
        'typing': 'silenceremove=start_periods=1:start_threshold=-40dB,atrim=0:0.75,afade=t=out:st=0.6:d=0.15',
        'pop': 'silenceremove=start_periods=1:start_threshold=-40dB,atrim=0:0.3,afade=t=out:st=0.2:d=0.1',
        'whoosh': 'atrim=0:1.35,afade=t=out:st=1.05:d=0.3',
        'impact': 'silenceremove=start_periods=1:start_threshold=-40dB,atrim=0:2.2,afade=t=out:st=1.5:d=0.7',
        'counter': 'atrim=0:0.9,afade=t=out:st=0.75:d=0.15',
        'kaching': 'silenceremove=start_periods=1:start_threshold=-40dB,atrim=0:1.8,afade=t=out:st=1.3:d=0.5',
        'chime': 'silenceremove=start_periods=1:start_threshold=-40dB,atrim=0:2.4,afade=t=out:st=1.7:d=0.7'}
import re
def peak(f):
    o=subprocess.run(['ffmpeg','-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.search(r'max_volume: (-?[\d.]+) dB',o).group(1))
inputs, filt, labels = ['-i', f'out5/{name}-video.mp4'], [], []
music_label=None
for i, (key, t, db) in enumerate(ev):
    if key == 'music':
        # Piano Beat (Option C): 0.5s intro, 2-bar phrase = 5.66s. Play 0-11.82, then repeat bars 6.16-11.82 (cut on bar lines)
        m = f'sfx3/{name}/music.mp3'; bed = f'sfx3/{name}/music-bed.wav'
        import math
        k = max(2, math.ceil((dur - 11.82) / 5.66) + 1)
        ins = []; fc = '[0:a]atrim=0:11.82,asetpts=PTS-STARTPTS[x0];'
        for j in range(1, k + 1): fc += f'[{j}:a]atrim=6.16:11.82,asetpts=PTS-STARTPTS[x{j}];'
        prev = 'x0'
        for j in range(1, k + 1):
            out = f'c{j}'; fc += f'[{prev}][x{j}]acrossfade=d=0.02:c1=tri:c2=tri' + (f'[{out}];' if j < k else ''); prev = out
        subprocess.check_call(['ffmpeg','-v','error','-y'] + sum([['-i', m] for _ in range(k + 1)], []) + ['-filter_complex', fc, bed])
        inputs += ['-i', bed]
    else:
        inputs += ['-i', f'sfx3/{name}/{key}.mp3']
    n = i + 1
    db = db - peak(f'sfx3/{name}/{key}.mp3')
    if key == 'music':
        f = f'[{n}:a]atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={dur-1.3:.3f}:d=1.3,volume={db}dB'
    else:
        f = f'[{n}:a]{PREP[key]},asetpts=PTS-STARTPTS,volume={db}dB,adelay={max(0,int((t-LEAD.get(key,0))*1000))}|{max(0,int((t-LEAD.get(key,0))*1000))}'
    filt.append(f + f',aformat=sample_rates=44100:channel_layouts=stereo[a{n}]')
    if key == 'music': music_label=f'[a{n}]'
    else: labels.append(f'[a{n}]')
nv = len(ev) + 1; inputs += ['-i', f'vo/{name}-vo-male.mp3']
filt.append(f'[{nv}:a]highpass=f=70,acompressor=threshold=0.12:ratio=2.5:attack=8:release=120:makeup=1.4,adelay=0|0,aformat=sample_rates=44100:channel_layouts=stereo,apad=whole_dur={dur:.3f},asplit=2[vo][vsc]')
filt.append(f'{"".join(labels)}amix=inputs={len(labels)}:normalize=0:dropout_transition=0,apad=whole_dur={dur:.3f}[sfx]')
filt.append(f'{music_label}[vsc]sidechaincompress=threshold=0.03:ratio=4:attack=10:release=350:makeup=1[duck]')
filt.append(f'[vo][sfx][duck]amix=inputs=3:normalize=0:dropout_transition=0,atrim=0:{dur:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,alimiter=limit=0.87:level=false[mix]')
tmp = f'out5/{name}-final6.tmp.mp4'
rc = subprocess.call(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', ';'.join(filt), '-map', '0:v', '-map', '[mix]',
                      '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp])
if rc == 0: os.replace(tmp, f'out5/{name}-final6.mp4')
print(name, 'mix rc', rc)
