# Video Script Generator Skill

**Base directory**: /Users/yuyang/.claude/skills/video-script-generator

Generate professional, street-style video scripts based on the "Industry Observer" (Street Sage) persona.

## Keywords
video script, content creation, industry observer, street sage, business analysis, viral video, script writing, short video, tiktok script, youtube script

## Description
This skill transforms raw materials (articles, thoughts, news) into a polished ~5-minute video script following the "Street Sage" persona:
- **Tone**: Casual, street-vibe, intellectual but grounded (CS PhD background).
- **Structure**: Hook (Street Encounter) -> Evidence (Case Studies + Theory) -> Uplift (Life/Career Value).
- **Visuals**: Includes AI Art Prompts for minimalist visual aids.

## Usage
When the user provides material and asks for a script:
1.  Read the current persona file (or use the cached context).
2.  Use the `script_generation_prompt.md` template.
3.  Inject the user's material.
4.  Generate the full script.

## Examples
> "Help me write a script about the 'Starbucks Price Hike' using the provided article."
> "Turn this thought about 'AI replacing junior devs' into a video script."

## Dependencies
- Persona File: `行业观察家_人设手册_V2.md` (Expected to be in the project root or context)
