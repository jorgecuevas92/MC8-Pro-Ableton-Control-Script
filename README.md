# MC8 Pro Ableton Control Script

Ableton Live 12 control surface script for the **Morningstar MC8 Pro**.

## Features

- **Transport:** play, stop, arrangement record
- **Clip launching:** a 3 × 2 grid of Session View clip slots, with each clip's color shown on its switch
- **Scenes and navigation:** launch scenes and move the session box around your set
- **Focus mode:** work on one clip slot: launch, record, stop, arm, delete, copy and paste
- **Rack chain switching:** switch between up to 4 chains of a Rack on the focused track
- **Live feedback:** clip colors, play state, and which navigation directions are available
- **Bank-aware:** the script only takes over while its own bank is selected. All other MC8 Pro banks keep working as usual

---

## Requirements

- Ableton Live 12
- Morningstar MC8 Pro, connected to your computer with MIDI in and out
- [Morningstar Editor](https://editor.morningstar.io/), to load the included bank

---

## Installation

1. Download or clone this repository.
2. Rename the folder to `MC8_Pro` (no spaces or hyphens).
3. Move the folder into your Ableton **Remote Scripts** folder:
   - macOS: `~/Music/Ableton/User Library/Remote Scripts/`
   - Windows: `\Users\<you>\Documents\Ableton\User Library\Remote Scripts\`
4. Restart Live.
5. In the Morningstar Editor, restore `Morningstar_MC8PRO_Bank_Backup_Ableton_*.json` into any bank of your MC8 Pro.
6. On the MC8 Pro, set the MIDI channel to **1**.
7. In Live, go to **Settings → Link, Tempo & MIDI**:
   - **Control Surface:** `MC8_Pro`
   - **Input:** your MC8 Pro port
   - **Output:** your MC8 Pro port
8. On the MC8 Pro, select the **Ableton** bank.

---

## Layout overview

| Page | Mode | Use |
|---|---|---|
| Page 1 | Transport | Play, stop, record |
| Page 2 | Launch mode (default) | Clip grid, scene launch, navigation |
| Page 2 | Focus mode | One clip slot plus rack chains |

Switch pages with your MC8 Pro's page controls.

---

## Page 1: Transport

| | | | |
|---|---|---|---|
| **E**: Play | **F**: Stop | **G**: Arrangement Record | **H**: – |
| **A**: – | **B**: – | **C**: – | **D**: – |

- Play and Record light up while Live is playing or recording.

---

## Page 2: Launch mode

| | | | |
|---|---|---|---|
| **M**: Track 1 · Scene 1 | **N**: Track 2 · Scene 1 | **O**: Track 3 · Scene 1 | **P**: Up / Left / Launch Scene 1 |
| **I**: Track 1 · Scene 2 | **J**: Track 2 · Scene 2 | **K**: Track 3 · Scene 2 | **L**: Down / Right / Launch Scene 2 |

- "Track 1" means the first track inside the session box, not the first track of your set.
- Live shows the session box as a colored frame in Session View.

### Clip switches (M, N, O, I, J, K)

| Action | Result |
|---|---|
| Tap a clip | Launch the clip, following its launch mode and quantization |
| Tap an empty slot on an armed track | Start recording into the slot |
| Tap an empty slot with a stop button | Stop the track |
| Hold (about 0.35 s) | Open **Focus mode** for this slot |

| Display | Meaning |
|---|---|
| Clip color, dimmed | Clip is stopped |
| Clip color, solid | Clip is playing or about to start |
| Play icon | Slot contains a clip |
| Record icon | Empty slot on an armed track |
| Stop icon | Empty slot with a stop button |
| Black, no icon | Empty slot without a stop button |
| Group track color | Group track slot |

### Navigation and scene switches (P, L)

| Action | P | L |
|---|---|---|
| Tap | Move up 2 scenes | Move down 2 scenes |
| Double-tap | Move left 3 tracks | Move right 3 tracks |
| Hold | Launch top scene | Launch bottom scene |

| Display | Meaning |
|---|---|
| `^` / `v` | More scenes above or below |
| `[<]` / `[>]` | More tracks to the left or right |
| LED on | Scene launch is queued |

---

## Page 2: Focus mode

Hold any clip switch to open Focus mode for that slot. The clip grid is replaced by controls for the focused slot and its track.

| | | | |
|---|---|---|---|
| **M**: Focused slot | **N**: Stop | **O**: Arm / Delete | **P**: Exit |
| **I**: Chain 1 | **J**: Chain 2 | **K**: Chain 3 | **L**: Chain 4 |

| Switch | Tap | Double-tap | Hold |
|---|---|---|---|
| **M**: Focused slot | Launch the clip or record into the slot | – | – |
| **N**: Stop | Stop all clips on the track | Copy or paste a clip | Add or remove the slot's stop button |
| **O**: Arm / Delete | Arm or disarm the track | – | Delete the clip in the slot |
| **P**: Exit | Return to Launch mode | – | Copy or paste a clip, then return to Launch mode |
| **I–L**: Chains | Select rack chain 1–4 | – | – |

- Leaving Focus mode disarms the focused track.

### Copy and paste a clip

1. Hold the source clip to open Focus mode.
2. Hold **P** to copy the clip and return to Launch mode.
3. Hold the destination slot to open Focus mode.
4. Hold **P** to paste the clip and return to Launch mode.

- Double-tapping **N** copies or pastes without leaving Focus mode.
- Audio clips paste only to audio tracks, and MIDI clips only to MIDI tracks.
- Pasting into a slot that already has a clip replaces that clip.
- Pasting to the wrong track type cancels the copy.

### Rack chain switching

Switches **I–L** select between the chains of a Rack on the focused track.

| Display | Meaning |
|---|---|
| Chain name and chain color | Chain available |
| LED on | Chain currently selected |
| Black, no label | No chain on this switch |

Setup in Live:

1. Put a Rack (Instrument, Audio Effect, MIDI Effect or Drum Rack) on the track. The script uses the **first** Rack on the track.
2. Map **Macro 1** to the Rack's **Chain Selector**.
3. Open the Chain Select Editor, right-click, and choose **Distribute Ranges Equally**.

- Only the first 4 chains are available.

---

## Using other banks

- The script only controls the MC8 Pro while the **Ableton** bank is selected.
- When you switch to another bank, the script pauses and that bank works as you configured it.
- When you return to the Ableton bank, the script resumes.

---

## Troubleshooting

| Problem | Check |
|---|---|
| `MC8_Pro` is missing from the Control Surface list | Folder name and location, then restart Live |
| Switches don't react | Ableton bank selected on the MC8 Pro, MIDI channel set to 1, Input port set in Live |
| Labels or colors don't update | Output port set in Live |
| Chain switches stay empty | A Rack is on the focused track |
| Chain switches select the wrong chain | Macro 1 mapped to the Chain Selector, ranges distributed equally |

---

## License

See [LICENSE.md](LICENSE.md).
