# Physical protocol, prospective
A–E AWAITING_PHYSICAL_DATA. No laboratory measurements available. Record equal-length forward and return windows on symmetric time grids, preserving raw frames separately. Use data/physical/LETTER.csv. Repeat 10 times for each setting. Compare position and sign-corrected velocity RMS via python scripts/physical.py FILE. Report individual errors, mean, SD and t interval if trials independent. Measure static tracking uncertainty σ with 100 frames. Define agreement prospectively as position RMS ≤ 3√2 σ, derivative as diagnostic only. Failure may reflect phase alignment or dissipation. Retain all trials. Use the same camera and ruler per series.
 
|ID and target|Setup, resolution and procedure|Change and hold fixed|Prediction and errors|Safety|
|---|---|---|---|---|
|A pendulum symmetry|Film light bob side-on at 120 fps, ruler 1 mm, track horizontal coordinate either side of turning point|release angle 5/15°, fixed length|small-angle cosine, drag and parallax|secure mount, clear arc|
|B spring return|Suspend light mass from rated spring, 120 fps, 1 mm ruler, track extension around maximum|change mass, fixed spring|period scales as square root of mass, friction|limit load, eye protection|
|C rolling retrace|Film small ball up gentle ramp and back, 120 fps, 2 mm grid|change slope, fixed ball|rolling loss and slip shift return|stop block, floor level|
|D audio waveform|Record own hand clap mono PCM 48 kHz 16 bit, reverse samples digitally, export normalized paired amplitudes|vary quantization, fixed gain|lossless RMS zero, require ≤1 LSB, clipping confounds acoustics|avoid loud playback|
|E coupled exchange|Two light pendulums linked by weak spring, film each as A, one CSV per bob, split at first bob extremum|vary coupling, fixed lengths|other bob need not turn simultaneously, occlusion|secure links|
|F logic|Enumerate four input pairs through CNOT twice in EXP-08-005|vary bits, fixed gate|zero exact bit errors required, check ordering|software only|
