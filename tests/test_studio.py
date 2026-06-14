from bard_season_studio.engine import build_media_package
from bard_season_studio.models import SeasonData
import json
from pathlib import Path


def sample_season():
    return SeasonData(
        season_id="season-01",
        title="The Summoning",
        window={"start": "2020-11-07", "end": "2021-06-30"},
        dominant_archetypes={"Guild Master": 0.74, "Bard": 0.72, "Observer": 0.65},
        source_metadata={"observation_count": 2633, "reply_share": 0.709},
        key_events=[
            {"label": "left job to launch startup", "role": "inciting_incident", "archetypes": ["Bard"]},
            {"label": "replied heavily into public conversations", "role": "pattern", "archetypes": ["Guild Master"]},
            {"label": "pitched private-sector UBI and system theories", "role": "artifact_seed", "archetypes": ["Theorist"]},
        ],
        lessons=["Identity becomes real when it creates obligations in public.", "Do not mistake response for proof."],
        decision_point="Gather the people, but force the gathering to produce an artifact.",
        cliffhanger="Can you build something with them before the story eats the work?",
        next_season="The Guild Experiment",
    )


def test_build_media_package_contains_episodes_shorts_scenes_voice_and_assembly():
    package = build_media_package(sample_season(), dry_run_voice=True)

    assert package.season_id == "season-01"
    assert len(package.episodes) >= 1
    assert len(package.shorts) >= 3
    assert len(package.scenes) >= 5
    assert package.voice["provider"] == "elevenlabs"
    assert package.voice["dry_run"] is True
    assert package.assembly["renderer"] == "ffmpeg"


def test_bard_scripts_include_transformation_and_cliffhanger():
    package = build_media_package(sample_season(), dry_run_voice=True)
    combined = "\n".join(scene.narration for scene in package.scenes)

    assert "became" in combined.lower() or "becoming" in combined.lower()
    assert "Can you build something with them before the story eats the work?" in combined


def test_shorts_are_vertical_and_have_hook_turn_cta():
    package = build_media_package(sample_season(), dry_run_voice=True)

    for short in package.shorts:
        assert short.aspect_ratio == "9:16"
        assert short.hook
        assert short.turn
        assert short.cta
        assert 20 <= short.target_duration_sec <= 75


def test_voice_payloads_are_elevenlabs_ready_without_calling_api():
    package = build_media_package(sample_season(), dry_run_voice=True)

    payloads = package.voice["payloads"]
    assert payloads
    assert payloads[0]["model_id"] == "eleven_multilingual_v2"
    assert "voice_settings" in payloads[0]
    assert "text" in payloads[0]


def test_time_war_short_slate_has_required_campaign_contract():
    root = Path(__file__).resolve().parents[1]
    slate = json.loads((root / "examples" / "time_war_short_slate.json").read_text())
    schema = json.loads((root / "schemas" / "time_war_short_slate.schema.json").read_text())

    required = set(schema["properties"]["shorts"]["items"]["required"])
    assert slate["campaign"]["id"] == "dispatches-from-the-time-war"
    assert "ride the time machine" in slate["desired_action"]["primary"]
    assert len(slate["shorts"]) >= 6

    for short in slate["shorts"]:
        assert required <= set(short)
        assert "{{TIME_MACHINE_SIGNUP_URL}}" in short["cta_line"]
        assert short["hook"]
        assert short["target_audience"]
        assert short["source_receipt"]
        assert short["field_location"]
        assert short["distribution_hypothesis"]
        assert short["falsifier"]
        assert len(short["season_roles"]) <= 3


def test_time_war_12_week_schedule_is_generation_ready_not_video_locked():
    root = Path(__file__).resolve().parents[1]
    schedule = json.loads((root / "examples" / "time_war_12_week_schedule.json").read_text())
    schema = json.loads((root / "schemas" / "time_war_12_week_schedule.schema.json").read_text())

    assert schema["properties"]["shorts"]["minItems"] == 84
    assert schedule["campaign"]["shorts_count"] == 84
    assert schedule["campaign"]["longform_count"] == 12
    assert len(schedule["shorts"]) == 84
    assert len(schedule["longforms"]) == 12
    assert "explicit approval" in schedule["operating_loop"]["public_action_guardrail"]

    dates = [short["publish_date"] for short in schedule["shorts"]]
    assert dates == sorted(dates)
    assert len(set(dates)) == 84

    for short in schedule["shorts"]:
        assert short["status"] == "planned_metadata_only"
        assert short["kind"] == "daily_short_frame_test"
        assert "ride the time machine" in short["desired_action"]
        assert "{{TIME_MACHINE_SIGNUP_URL}}" in short["cta_line"]
        assert "Generate actual script/video on publish day" in short["generation_rule"]
        assert "falsifier" in short
        assert "signups_24h" in short["outcome_fields_required"]
        assert "p_plus_replies" in short["outcome_fields_required"]

    for longform in schedule["longforms"]:
        assert longform["status"] == "planned_metadata_only"
        assert longform["bounty_currency"] == "$MARVIN"
        assert "No automatic token transfer" in longform["payment_guardrail"]
        assert "daily_short_outcomes_for_week" in longform["source_inputs"]
