"""
Batch driver for Ch.2-13's Kokoro-narrated lessons. Deviates from the one-driver-per-lesson
convention (build_1_1.py etc.) on purpose -- 45 lessons would mean 45 near-identical
boilerplate files; a manifest-driven loop is more maintainable at this scale. Re-derives
each lesson's real itemNum from its actual lessons/*.md filename (not from the .py script's
own name) since that's what the live app's narratedUrl lookup keys off -- getting this
wrong would silently 404 in the app despite the file existing on disk.

Usage: python3 narrated-lessons/_build/build_kokoro_batch.py [--only 2,3] [--skip-existing]
"""
import argparse
import glob
import html
import importlib.util
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kokoro_builder import build_lesson

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

CHAPTER_SLUGS = {
    1: 'ch01-why-java-for-frc',
    2: 'ch02-variables-and-types', 3: 'ch03-apis-libraries-and-documentation',
    4: 'ch04-using-objects-and-calling-methods', 5: 'ch05-control-structures',
    6: 'ch06-strings', 7: 'ch07-the-class-blueprint', 8: 'ch08-constructors-and-this',
    9: 'ch09-storing-data', 10: 'ch10-2d-arrays', 11: 'ch11-enums-named-choices',
    12: 'ch12-exceptions-and-try-catch', 13: 'ch13-common-gotchas',
    14: 'ch14-why-design-patterns', 15: 'ch15-advanced-collections',
    16: 'ch16-writing-your-own-generics', 17: 'ch17-inheritance-and-abstractions',
    18: 'ch18-polymorphism-many-forms', 19: 'ch19-interfaces-as-contracts',
    20: 'ch20-the-io-layer-pattern', 21: 'ch21-static-factories',
    22: 'ch22-the-builder-pattern', 23: 'ch23-encapsulation-and-final',
    24: 'ch24-optional-avoiding-null-pointer-exceptions',
    25: 'ch25-command-based-programming',
    26: 'ch26-architecture-takeaways', 27: 'ch27-program-design-and-abstraction',
    28: 'ch28-algorithms-searching-sorting-recursion',
    29: 'ch29-git-and-github-basics', 30: 'ch30-git-history-and-merging',
    31: 'ch31-dev-environment-and-tooling',
    32: 'ch32-unit-testing', 33: 'ch33-wpilib-geometry',
    34: 'ch34-vendor-units-and-conversions', 35: 'ch35-wpilib-timers', 36: 'ch36-networktables',
    37: 'ch37-wpilib-commands', 38: 'ch38-command-scheduler', 39: 'ch39-wpilib-triggers', 40: 'ch40-robot-alerts',
    41: 'ch41-hardware-fundamentals', 42: 'ch42-vendor-libraries-rev-spark', 43: 'ch43-subsystems-io-layer',
    44: 'ch44-subsystems-ii-advanced', 45: 'ch45-team-utilities-i', 46: 'ch46-field-constants', 49: 'ch49-advantagescope-i-visualization', 50: 'ch50-advantagescope-ii-custom-3d-assets', 51: 'ch51-troubleshooting-i-runtime-debug', 52: 'ch52-troubleshooting-ii-can-and-sim', 53: 'ch53-control-fundamentals', 54: 'ch54-motion-profiles', 55: 'ch55-flywheel-and-state-coordination', 56: 'ch56-drivetrain-i-kinematics-and-field-relative-driving', 57: 'ch57-drivetrain-ii-the-swerve-subsystem', 58: 'ch58-odometry-and-pose-estimation', 59: 'ch59-photonvision', 60: 'ch60-apriltags-and-pose', 61: 'ch61-aiming-and-drive-to-pose', 62: 'ch62-autonomous-i', 63: 'ch63-autonomous-ii-path-planning-with-choreo',
    47: 'ch47-advantagekit-autologging', 48: 'ch48-log-replay',
}

CHAPTER_NAMES = {
    1: 'Why Java for FRC',
    2: 'Variables & Types', 3: 'APIs, Libraries & Documentation',
    4: 'Using Objects & Calling Methods', 5: 'Control Structures', 6: 'Strings',
    7: 'The Class Blueprint', 8: 'Constructors & "this"', 9: 'Storing Data',
    10: '2D Arrays', 11: 'Enums: Named Choices', 12: 'Exceptions & try/catch',
    13: 'Common Gotchas', 14: 'Why Design Patterns?', 15: 'Advanced Collections',
    16: 'Writing Your Own Generics', 17: 'Inheritance & Abstractions',
    18: 'Polymorphism: Many Forms', 19: 'Interfaces as Contracts',
    20: 'The IO-Layer Pattern', 21: 'Static Factories', 22: 'The Builder Pattern',
    23: 'Encapsulation & final', 24: 'Optional: Avoiding NullPointerExceptions',
    25: 'Command-Based Programming',
    26: 'Architecture Takeaways', 27: 'Program Design & Abstraction',
    28: 'Algorithms: Searching, Sorting & Recursion',
    29: 'Git & GitHub Basics', 30: 'Git: History & Merging', 31: 'Dev Environment & Tooling',
    32: 'Unit Testing', 33: 'WPILib Geometry',
    34: 'Vendor Units & Conversions', 35: 'WPILib Timers', 36: 'NetworkTables', 37: 'WPILib Commands',
    38: 'Command Scheduler', 39: 'WPILib Triggers', 40: 'Robot Alerts',
    41: 'Hardware Fundamentals', 42: 'Vendor Libraries: REV SPARK', 43: 'Subsystems I',
    44: 'Subsystems II: Advanced', 45: 'Team Utilities I', 46: 'Field Constants', 49: 'AdvantageScope I: Visualization', 50: 'AdvantageScope II: Custom 3D Assets', 51: 'Troubleshooting I: Runtime Debug', 52: 'Troubleshooting II: CAN & Sim', 53: 'Control Fundamentals', 54: 'Motion Profiles', 55: 'Flywheel & Simple State Coordination', 56: 'Drivetrain I: Kinematics & Field-Relative Driving', 57: 'Drivetrain II: The Swerve Subsystem', 58: 'Odometry & Pose Estimation', 59: 'PhotonVision', 60: 'AprilTags & Pose', 61: 'Aiming & Drive-to-Pose', 62: 'Autonomous I', 63: 'Autonomous II: Path Planning with Choreo',
    47: 'AdvantageKit: AutoLogging', 48: 'Log Replay',
}

# One voice per chapter -- see docs/kokoro-tts-process.md for the full table/rationale.
CHAPTER_VOICES = {
    1: 'af_heart',
    2: 'am_echo', 3: 'af_jessica', 4: 'am_puck', 5: 'af_heart', 6: 'bm_fable',
    7: 'bf_emma', 8: 'am_echo', 9: 'af_jessica', 10: 'am_puck', 11: 'af_heart',
    12: 'bm_fable', 13: 'bf_emma', 14: 'af_jessica', 15: 'am_echo', 16: 'af_heart',
    17: 'am_puck', 18: 'bf_emma', 19: 'bm_fable', 20: 'af_jessica', 21: 'am_echo',
    22: 'af_heart', 23: 'am_puck', 24: 'bf_emma', 25: 'am_echo',
    26: 'af_jessica', 27: 'bm_fable', 28: 'af_heart',
    29: 'am_puck', 30: 'bf_emma', 31: 'am_echo',  # Joe, 11-30-2026
    32: 'af_jessica', 33: 'bm_fable',
    34: 'am_echo', 35: 'af_heart', 36: 'am_puck', 37: 'bf_emma', 38: 'bm_fable', 39: 'af_jessica', 40: 'am_echo',
    41: 'af_heart', 42: 'am_puck', 43: 'bf_emma',
    44: 'bm_fable', 45: 'af_jessica', 46: 'am_puck', 49: 'bf_emma', 50: 'af_jessica', 51: 'am_puck', 52: 'bm_fable', 53: 'am_echo', 54: 'af_heart', 55: 'bf_emma', 56: 'af_jessica', 57: 'am_puck', 58: 'bm_fable', 59: 'am_echo', 60: 'af_heart', 61: 'bf_emma', 62: 'af_jessica', 63: 'am_puck',
    47: 'am_echo', 48: 'af_heart',
}


def item_num_from_filename(stem):
    m = re.match(r'^([\d.]+(?:-[\d.]+)?)-(.+)$', stem)
    if not m:
        raise ValueError(f"can't parse item number from {stem!r}")
    return m.group(1)


def lesson_title(md_path):
    # First H1 — not the first line, which is the frontmatter's opening "---".
    with open(md_path) as f:
        for line in f:
            if line.startswith('# '):
                return line[2:].strip()
    raise ValueError(f"no H1 title in {md_path}")


def python_module_suffix(item_num, sibling_item_nums=()):
    # A dot-less item ("11") maps to lesson_11_1.py -- unless the same chapter
    # also has a real "N.1" lesson (Ch.19: "19" + "19.1"), which would collide,
    # so the dot-less one takes lesson_N_0.py instead.
    first_seg = item_num.split('-')[0]
    if '.' in first_seg:
        return first_seg.replace('.', '_')
    if f'{first_seg}.1' in {s.split('-')[0] for s in sibling_item_nums}:
        return f'{first_seg}_0'
    return f'{first_seg}_1'


def import_beats(build_dir, chapter_num, module_suffix):
    module_path = os.path.join(build_dir, f'lesson_{chapter_num}_{module_suffix.split("_", 1)[1]}.py')
    spec = importlib.util.spec_from_file_location(f"lesson_mod_{chapter_num}_{module_suffix}", module_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.BEATS


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--only', help='comma-separated chapter numbers, e.g. 2,3')
    parser.add_argument('--skip-existing', action='store_true')
    args = parser.parse_args()

    chapters = sorted(CHAPTER_SLUGS)
    if args.only:
        wanted = {int(x) for x in args.only.split(',')}
        chapters = [c for c in chapters if c in wanted]

    built, skipped, failed = 0, 0, []

    for ch in chapters:
        slug = CHAPTER_SLUGS[ch]
        voice = CHAPTER_VOICES[ch]
        lessons_dir = os.path.join(REPO_ROOT, 'lessons', slug)
        build_dir = os.path.join(REPO_ROOT, 'narrated-lessons', '_build', f'ch{ch:02d}')
        out_dir = os.path.join(REPO_ROOT, 'narrated-lessons', slug)
        audio_root = os.path.join(REPO_ROOT, 'narrated-lessons', f'ch{ch:02d}-audio')

        md_files = sorted(glob.glob(os.path.join(lessons_dir, '*.md')))
        item_nums = [item_num_from_filename(os.path.splitext(os.path.basename(m))[0]) for m in md_files]
        for md_path in md_files:
            stem = os.path.splitext(os.path.basename(md_path))[0]
            item_num = item_num_from_filename(stem)
            title = lesson_title(md_path)
            suffix = python_module_suffix(item_num, item_nums)

            html_out_path = os.path.join(out_dir, f'{item_num}-narrated-lesson.html')
            if args.skip_existing and os.path.exists(html_out_path):
                print(f"SKIP (exists): {html_out_path}")
                skipped += 1
                continue

            module_file = os.path.join(build_dir, f'lesson_{suffix}.py')
            if not os.path.exists(module_file):
                print(f"MISSING SCRIPT for {item_num} ({title}): expected {module_file}")
                failed.append((item_num, "missing script file"))
                continue

            spec = importlib.util.spec_from_file_location(f"lesson_mod_{ch}_{suffix}", module_file)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            beats = mod.BEATS

            audio_dir = os.path.join(audio_root, item_num)

            print(f"\n=== Ch.{item_num} — {title} (voice={voice}, {len(beats)} beats) ===")
            try:
                build_lesson(
                    page_title=html.escape(f'Ch.{item_num} — {title}', quote=False),
                    playerbar_title=html.escape(f'Ch.{item_num} — {title}', quote=False),
                    beats=beats,
                    voice=voice,
                    audio_dir=audio_dir,
                    html_out_path=html_out_path,
                )
                built += 1
            except Exception as e:
                print(f"FAILED: {item_num}: {e}")
                failed.append((item_num, str(e)))

    print(f"\n\nDone. Built {built}, skipped {skipped}, failed {len(failed)}.")
    if failed:
        print("Failures:")
        for item_num, err in failed:
            print(f"  {item_num}: {err}")
        sys.exit(1)


if __name__ == '__main__':
    main()
