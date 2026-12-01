# Eye Health Knowledge Graph (open template)

An open, copyable knowledge map of eye health, myopia and eye-care equipment, built as an Obsidian vault and maintained with **Claude Code** as an AI operations and knowledge-graph tool.

It comes from an Australian optometry practice focused on children's myopia control. The full internal version runs the practice's marketing, bookings, recalls and team training. This public slice shares the **pattern**, so other clinics and small businesses can copy it.

> Educational only. Not medical advice. Nothing here diagnoses, prescribes or replaces an examination by a qualified practitioner.

## Why this exists
- **Myopia awareness.** Myopia is becoming far more common worldwide. Families need clear, honest information about measuring and managing it.
- **Science learning.** Optometry combines physics, biology, chemistry and psychology. A linked map of the eye is a good way to show children why science matters.
- **AI for non-developers.** Clinicians and small-business owners can use Claude Code to build and maintain a knowledge base like this without writing much code.

## What's inside
| Folder | Contents |
|---|---|
| `00 Home` | Start page linking everything |
| `01 Themes` | Myopia management, eye development, older-adult eye disease, lifestyle vision |
| `02 Conditions` | Myopia, glaucoma, diabetic retinopathy, macular degeneration and more |
| `03 Tests and Treatments` | Axial length, OCT, fundus photography, visual fields, myopia options |
| `04 Equipment` | Equipment map: REVO FC (SD-OCT + fundus camera) and PTS perimeter capability maps; TODO slots for other devices |
| `05 Holistic Health Links` | Shared-care pattern linking eye findings with GP and allied health |
| `06 How to build the graph` | How to view or regenerate the graph |
| `tools/build_graph.py` | Builds `graph/graph.json` and a Mermaid diagram from the `[[wikilinks]]` |

## Use it
1. Download or clone the repo and open the folder as a vault in [Obsidian](https://obsidian.md). Open Graph view.
2. Or run `python3 tools/build_graph.py` to regenerate `graph/graph.json` and `graph/graph.mmd`.
3. Replace the TODO items in `04 Equipment` with your own clinic's equipment.

## How Claude Code is used
- Reads source notes and research summaries and drafts linked, plain-language notes.
- Keeps links consistent and finds gaps (missing nodes, orphan notes).
- Turns manufacturer specifications into capability maps linked to conditions and tests.
- Checks every file for private data before anything is published.

## Ground rules for contributors
- No patient, staff, financial, price or contact data.
- Educational wording; no clinical claims or testimonials (Australian Ahpra advertising rules apply to health services).
- Cite public sources (guidelines, peer-reviewed papers, manufacturer pages).

## Licence
- Notes and diagrams: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (see `LICENSE-CONTENT`).
- Code in `tools/`: MIT (see `LICENSE`).

Product names belong to their owners. Equipment notes summarise public manufacturer information for learning and are not endorsements.
