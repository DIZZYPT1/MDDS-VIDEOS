"""
THE ZERO ØUT METHOD™ CLINICAL EXERCISE, INTERACTIVE TRAINER & VISUAL PICTURE MASTER LIBRARY
Comprehensive Prescribable Vestibular, Oculomotor & Neuro-Somatic Home Exercise Protocols
Author: Brian Werner, PT, MPT
Copyright © 2026 Brian Werner, PT, MPT. All Rights Reserved. Patent Pending.
"""

CLINICAL_EXERCISE_CATEGORIES = {
    "grounding": {
        "title": "ZOM™ Top-Down Reverse Grounding (0.0 Lux Mask • Standing → Floor) & Developmental Transitions",
        "icon": "fa-person-walking-arrow-right",
        "color": "emerald"
    },
    "oculomotor_substitution": {
        "title": "Oculomotor Trainers: Smooth Pursuit Substitution, Saccadic & Anti-Saccade",
        "icon": "fa-arrows-split-up-and-left",
        "color": "sky"
    },
    "gaze_stability": {
        "title": "Gaze Stabilization, VOR x1/x2, VOR Cancellation & uHIT Trainers",
        "icon": "fa-eye",
        "color": "teal"
    },
    "cervico_ocular": {
        "title": "Cervico-Ocular, 7 Head Positions & Joint Position Error (JPE / CPI)",
        "icon": "fa-arrows-to-dot",
        "color": "indigo"
    },
    "vergence": {
        "title": "Binocular Vergence, Brock String & Rod-and-Frame (SVV)",
        "icon": "fa-ellipsis",
        "color": "blue"
    },
    "optokinetic": {
        "title": "6DoF Optokinetic Generators, Central Tunnel Gaze Hold™ & VVM",
        "icon": "fa-compass",
        "color": "cyan"
    },
    "autonomic": {
        "title": "Parasympathetic Washout, Mayer Wave 4-7-8 & Acoustic Reset",
        "icon": "fa-lungs",
        "color": "purple"
    }
}

CLINICAL_EXERCISES_MASTER = [
    # ==========================================================================
    # 0. ZOM™ TOP-DOWN 9-STATION REVERSE GROUNDING WITHOUT VISION (0.0 LUX MASK)
    # ==========================================================================
    {
        "id": "ex_rg_01_corner_standing",
        "category": "grounding",
        "name": "Reverse Grounding Station 1: Safe Room Corner Standing — Without Support (Wide → Narrow)",
        "description": "Stand safely inside a 90° room corner (two walls right behind you, no hand contact) wearing your 3D concave 0.0 Lux Wash-Øut Mask™ with BOTH EYES GENTLY OPEN (optional waist + ankle weights). Execute all 7 Head Positions x 5-second holds (1A Wide Base → 1B Feet Together).",
        "default_dosage": "1–2 sets x 7 Head Positions x 5s holds (35–70s)",
        "frequency": "1x - 2x daily",
        "position": "Station 1: Safe Room Corner Standing (Unsupported)",
        "surface": "Firm Floor Mat in 90° Corner",
        "target_condition": ["MdDS", "PPPD", "Benzodiazepine Taper Prep", "Visual Dependency"],
        "image_url": "/static/zom_exercises/zom_rg_01_corner_standing_unsupported_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_7hp_mode2_0lux_washout_mask.jpg"
    },
    {
        "id": "ex_rg_02_wall_standing",
        "category": "grounding",
        "name": "Reverse Grounding Station 2: Standing With Upper Back Against Wall (Wide → Narrow)",
        "description": "Keep your wide stance (2A) then feet together (2B) while letting your upper back and shoulder blades rest lightly against the smooth wall behind you inside your 0.0 Lux concave mask (eyes gently OPEN). Perform all 7 Head Positions x 5-second holds.",
        "default_dosage": "1–2 sets x 7 Head Positions x 5s holds (35–70s)",
        "frequency": "1x - 2x daily",
        "position": "Station 2: Back-to-Wall Supported Standing",
        "surface": "Firm Floor Against Smooth Wall",
        "target_condition": ["MdDS", "PPPD", "Benzodiazepine Taper Prep"],
        "image_url": "/static/zom_exercises/zom_rg_02_wall_supported_standing_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_7hp_mode2_0lux_washout_mask.jpg"
    },
    {
        "id": "ex_rg_03_chair_sitting",
        "category": "grounding",
        "name": "Reverse Grounding Station 3: Sturdy Stationary Armchair (Unsupported → Supported)",
        "description": "Seated in a sturdy stationary four-legged chair with armrests (NEVER a rolling stool): (3A) Unsupported — arms crossed over chest, feet lifted ~2 inches off floor; then (3B) Supported — both feet planted flat on floor, hands resting on chair armrests. Eyes gently OPEN in 0.0 Lux mask across all 7 Head Positions x 5s.",
        "default_dosage": "1–2 sets x 7 Head Positions x 5s holds",
        "frequency": "1x - 2x daily",
        "position": "Station 3: Sturdy Stationary Chair (3A Unsupported → 3B Supported)",
        "surface": "Sturdy Non-Rolling Armchair",
        "target_condition": ["MdDS", "PPPD", "Benzodiazepine Taper Prep"],
        "image_url": "/static/zom_exercises/zom_rg_03_chair_sitting_unsupported_supported_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_7hp_mode2_0lux_washout_mask.jpg"
    },
    {
        "id": "ex_rg_04_half_kneeling",
        "category": "grounding",
        "name": "Reverse Grounding Station 4: Half-Kneeling Right & Left on Soft Knee Pad",
        "description": "Positioned safely beside a wall or bed with a thick soft pillow or foam pad under your bottom knee so the knee never hurts: execute all 7 Head Positions x 5s with Right foot forward (4A), then switch to Left foot forward (4B) inside your 0.0 Lux mask (eyes OPEN).",
        "default_dosage": "1–2 sets x 7 Head Positions x 5s holds (Each Side)",
        "frequency": "1x - 2x daily",
        "position": "Station 4: Half-Kneeling Right & Left",
        "surface": "Soft Foam Pad / Pillow Beside Wall",
        "target_condition": ["MdDS", "PPPD", "Benzodiazepine Taper Prep"],
        "image_url": "/static/zom_exercises/zom_rg_04_half_kneeling_pad_right_left_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_7hp_mode2_0lux_washout_mask.jpg"
    },
    {
        "id": "ex_rg_05_tall_kneeling",
        "category": "grounding",
        "name": "Reverse Grounding Station 5: Tall Kneeling on Soft Knee Pad (Knees Together → Wide Base)",
        "description": "Kneel upright on both knees resting comfortably on a soft pillow/foam pad beside a wall or bed inside your 0.0 Lux mask (eyes OPEN): starter wide base with knees apart (5B), progressing to knees together (5A) → knees apart (5B) across all 7 Head Positions x 5s.",
        "default_dosage": "1–2 sets x 7 Head Positions x 5s holds",
        "frequency": "1x - 2x daily",
        "position": "Station 5: Tall Kneeling",
        "surface": "Soft Foam Pad / Pillow Beside Wall",
        "target_condition": ["MdDS", "PPPD", "Benzodiazepine Taper Prep"],
        "image_url": "/static/zom_exercises/zom_rg_05_tall_kneeling_pad_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_7hp_mode2_0lux_washout_mask.jpg"
    },
    {
        "id": "ex_rg_06_countertop_pushup",
        "category": "grounding",
        "name": "Reverse Grounding Station 6: Countertop Modified Incline Push-Up Position",
        "description": "Place both hands on the front edge of a sturdy waist-high countertop in a comfortable angled incline plank (starter hands shoulder-width apart; full progression 6A Hands Together → 6B Hands Apart). Eyes gently OPEN in 0.0 Lux mask across all 7 Head Positions x 5s.",
        "default_dosage": "1–2 sets x 7 Head Positions x 5s holds",
        "frequency": "1x - 2x daily",
        "position": "Station 6: Countertop Incline Plank",
        "surface": "Sturdy Kitchen / Bathroom Countertop",
        "target_condition": ["MdDS", "PPPD", "Benzodiazepine Taper Prep"],
        "image_url": "/static/zom_exercises/zom_rg_06_countertop_incline_pushup_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_7hp_mode2_0lux_washout_mask.jpg"
    },
    {
        "id": "ex_rg_07_quadruped",
        "category": "grounding",
        "name": "Reverse Grounding Station 7: Quadruped All Fours (and Bird-Dog Progression)",
        "description": "Come down onto a firm floor mat on hands and knees (hands under shoulders, knees under hips, neutral spine) inside your 0.0 Lux mask (eyes OPEN) and hold all 7 Head Positions x 5s. Full progression precedes All Fours with Bird-Dogs (7A/7B → 7C Quadruped).",
        "default_dosage": "1–2 sets x 7 Head Positions x 5s holds",
        "frequency": "1x - 2x daily",
        "position": "Station 7: Quadruped (All Fours)",
        "surface": "Firm Yoga / Floor Mat",
        "target_condition": ["MdDS", "PPPD", "Benzodiazepine Taper Prep"],
        "image_url": "/static/zom_exercises/zom_rg_07_quadruped_all_fours_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_birddog_quadruped_0lux.jpg"
    },
    {
        "id": "ex_rg_08_modified_plank",
        "category": "grounding",
        "name": "Reverse Grounding Station 8: Modified Plank on Forearms/Elbows & Knees",
        "description": "Lower onto both forearms/elbows and both knees on the floor mat so your center of mass rests right above the ground inside your 0.0 Lux mask (eyes OPEN). Execute all 7 Head Positions x 5s holds.",
        "default_dosage": "1–2 sets x 7 Head Positions x 5s holds",
        "frequency": "1x - 2x daily",
        "position": "Station 8: Modified Forearm-and-Knees Plank",
        "surface": "Firm Yoga / Floor Mat",
        "target_condition": ["MdDS", "PPPD", "Benzodiazepine Taper Prep"],
        "image_url": "/static/zom_exercises/zom_rg_08_modified_plank_elbows_knees_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_7hp_mode2_0lux_washout_mask.jpg"
    },
    {
        "id": "ex_rg_09_floor_zero",
        "category": "grounding",
        "name": "Reverse Grounding Station 9: Horizontal Floor Zero Decompression (Prone → R Side → L Side → Supine Out)",
        "description": "Unstrap ankle/waist weights to experience the unweighted kinesthetic aftereffect while keeping your 0.0 Lux mask on (eyes gently OPEN). Rest sequentially on Stomach/Prone (9A), Right Side (9B), Left Side (9C), and Flat on Back/Supine Zero (9D) with slow 4s nasal inhale / 6s exhale until nervous system melts into floor stillness.",
        "default_dosage": "30–60s each on Prone, Right Side, Left Side → 2–3 mins Supine Rest",
        "frequency": "1x - 2x daily",
        "position": "Station 9: Prone → Right Side → Left Side → Supine Zero",
        "surface": "Firm Floor Mat + Thin Head Pillow",
        "target_condition": ["MdDS", "PPPD", "Benzodiazepine Taper Prep"],
        "image_url": "/static/zom_exercises/zom_rg_09_floor_zero_4pos_decompression_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_9090_washout_anchor.jpeg"
    },
    # ==========================================================================
    # 1. ZOM™ DEVELOPMENTAL POSTURES, SUPINE-TO-SIT, SIT-TO-STAND & REVERSE GROUNDING
    # ==========================================================================
    {
        "id": "ex_p1_grounding",
        "category": "grounding",
        "name": "ZOM™ 90/90 & Hook-Lying Supine Washout Anchor (p1 Posture)",
        "description": "Lie flat on back in 90/90 or hook-lying with head stationary. Engage heel and sacral floor contact inside 0.0 Lux Wash-Øut Mask™ (eyes open) to flood brainstem with terrestrial stillness.",
        "default_dosage": "5 minutes immediately following OPK flow session",
        "frequency": "2x daily",
        "position": "Supine 90/90 or Hook-Lying (p1)",
        "surface": "Firm Mat / Floor",
        "target_condition": ["MdDS", "PPPD", "Vestibular Hypofunction", "Post-Concussion"],
        "image_url": "/static/zom_exercises/zom_9090_washout_anchor.jpeg",
        "video_url": "/static/zom_exercises/zom_hook_lying_washout_anchor.jpeg"
    },
    {
        "id": "ex_zom_supine_side_prone_vr",
        "category": "grounding",
        "name": "ZOM™ Ontogenetic Floor Zero Sequence (Supine → Side-Lying R/L → Prone)",
        "description": "Horizontal developmental floor sequence across Supine, Right Side-Lying, Left Side-Lying, and Prone with Vision Denied (0.0 Lux Mask) or calibrated VR goggles.",
        "default_dosage": "1–2 sets x 35–70 seconds per floor station",
        "frequency": "1x - 2x daily",
        "position": "Supine / Side-Lying / Prone",
        "surface": "Firm Floor Mat",
        "target_condition": ["MdDS", "PPPD", "Visual Snow Syndrome"],
        "image_url": "/static/zom_exercises/zom_supine_sideling_prone_vr.jpeg",
        "video_url": "/static/zom_exercises/zom_vision_removed_training_supine_side_right_left.jpg"
    },
    {
        "id": "ex_zom_prone_axial_extension",
        "category": "grounding",
        "name": "ZOM™ Prone on Elbows with Early Axial Extension (Landau Prep)",
        "description": "Prone developmental loading on forearms/elbows with gentle axial cervical elongation to rebuild otolithic graviceptive alignment without upright fall threat.",
        "default_dosage": "2 sets x 35 seconds (7 Head Positions x 5s)",
        "frequency": "1x - 2x daily",
        "position": "Prone on Elbows",
        "surface": "Firm Mat",
        "target_condition": ["PPPD", "MdDS", "Post-Concussion"],
        "image_url": "/static/zom_exercises/zom_prone_with_axial_extension_early.jpeg",
        "video_url": "/static/zom_exercises/pppd_management_4_positions_in_tier_1.jpeg"
    },
    {
        "id": "ex_zom_supine_to_sit_recovery",
        "category": "grounding",
        "name": "ZOM™ Supine-to-Sit & Ground Recovery to Chair (Praxia 'Snail & Feather')",
        "description": "Slow, unbraced developmental transition from supine floor zero through side-lying/quadruped up into supported chair sitting with Eyes Open or Vision Denied.",
        "default_dosage": "5 slow, controlled transitions below symptom threshold",
        "frequency": "2x daily",
        "position": "Supine → Side-Lying → Seated Chair",
        "surface": "Floor Mat to Sturdy Chair",
        "target_condition": ["PPPD", "MdDS", "Orthostatic / Autonomic Dizziness"],
        "image_url": "/static/zom_exercises/zom_ground_recovery_to_chair_vision_denied.jpeg",
        "video_url": "/static/zom_exercises/v2_s2_45_degree_sitting_vision_denied.jpeg"
    },
    {
        "id": "ex_zom_sit_to_stand",
        "category": "grounding",
        "name": "ZOM™ Controlled Sit-to-Stand Praxia Transition (5x Sit-to-Stand Progression)",
        "description": "Smooth vertical graviceptive transition from seated firm support to upright stance without cervical co-contraction or visual edge-clutching. Progress from Eyes Open to Vision Denied.",
        "default_dosage": "2 sets x 5 slow controlled repetitions",
        "frequency": "2x daily",
        "position": "Seated Firm Chair → Bipedal Stance",
        "surface": "Firm Floor",
        "target_condition": ["PPPD", "MdDS", "Vestibular Hypofunction", "Fall Prevention"],
        "image_url": "/static/zom_exercises/sit_to_stand.png",
        "video_url": "/static/zom_exercises/zom_rg_03_chair_sitting_unsupported_supported_0lux.jpg"
    },
    {
        "id": "ex_zom_quadruped_birddog",
        "category": "grounding",
        "name": "ZOM™ Quadruped & Bird-Dog Progression (Vision Denied / VR)",
        "description": "All-fours developmental loading progressing from static quadruped to single-arm and opposite-arm/opposite-leg Bird-Dog while wearing 0.0 Lux blackout mask or VR goggles.",
        "default_dosage": "2 sets x 5 reps per side (5-second holds)",
        "frequency": "1x - 2x daily",
        "position": "Quadruped / Bird-Dog",
        "surface": "Floor Mat",
        "target_condition": ["MdDS", "PPPD", "Post-Concussion"],
        "image_url": "/static/zom_exercises/zom_bird_dogs_vision_denied.jpeg",
        "video_url": "/static/zom_exercises/zom_quadruped_vision_denied.jpeg"
    },
    {
        "id": "ex_zom_plank_counter_pushup",
        "category": "grounding",
        "name": "ZOM™ Countertop Modified Push-Up & Plank Grounding",
        "description": "Closed-chain upper/lower extremity proprioceptive loading starting from incline countertop push-up position and progressing to floor plank / modified plank.",
        "default_dosage": "1–2 sets x 35 seconds (7 Head Positions x 5s)",
        "frequency": "1x daily",
        "position": "Incline Countertop Push-Up → Floor Plank",
        "surface": "Sturdy Countertop / Floor Mat",
        "target_condition": ["MdDS", "PPPD"],
        "image_url": "/static/zom_exercises/v2_s1_modified_push_up.jpeg",
        "video_url": "/static/zom_exercises/v2_s1_plank.jpeg"
    },
    {
        "id": "ex_zom_kneeling_progression",
        "category": "grounding",
        "name": "ZOM™ Tall Kneeling & Half-Kneeling (R/L) Sensory Reweighting",
        "description": "Intermediate anti-gravity pelvic/trunk control on soft knee pad next to wall or bed (Tall Kneeling wide/narrow and Half-Kneeling Right/Left) with Eyes Open or Vision Denied.",
        "default_dosage": "1–2 sets x 35 seconds per station",
        "frequency": "1x - 2x daily",
        "position": "Tall Kneeling & Half-Kneeling",
        "surface": "Foam Pad / Pillow Next to Wall",
        "target_condition": ["MdDS", "PPPD", "Vestibular Hypofunction"],
        "image_url": "/static/zom_exercises/zom_tall_kneeling_foam_vision_denied.jpeg",
        "video_url": "/static/zom_exercises/v1_s1_half_kneeling_man_and_woman_4_way.jpeg"
    },
    {
        "id": "ex_zom_toe_heel_abduction",
        "category": "grounding",
        "name": "ZOM™ Standing Toe/Heel Raises & Hip Abduction (Corner Safe)",
        "description": "Ankle-hip somatosensory calibration in safe room corner: rhythmic toe raises, heel raises, and frontal-plane hip abduction across Eyes Open, Vision Denied, and DESTEK V5.",
        "default_dosage": "2 sets x 10 slow repetitions each",
        "frequency": "2x daily",
        "position": "Standing in Safe Corner",
        "surface": "Firm Floor",
        "target_condition": ["PPPD", "MdDS", "Vestibular Hypofunction"],
        "image_url": "/static/zom_exercises/zom_toe_and_heel_raises_v1_d4.jpeg",
        "video_url": "/static/zom_exercises/zom_abduction_v1_d4.jpeg"
    },
    {
        "id": "ex_zom_marching_4way_stepping",
        "category": "grounding",
        "name": "ZOM™ High Marches & 4-Way Stepping (Vision Stable → Vision Denied → VR)",
        "description": "Dynamic weight-transfer drills combining corner marching, anterior/posterior/lateral 4-way stepping, and 360° CW/CCW turns in place to extinguish lateral sway and veering.",
        "default_dosage": "2 sets x 60 seconds per stage",
        "frequency": "1x - 2x daily",
        "position": "Dynamic Standing (Safe Corner)",
        "surface": "Firm Floor",
        "target_condition": ["PPPD", "MdDS", "Visual Vertigo", "BVH"],
        "image_url": "/static/zom_exercises/zom_march_toes_4_way_vision_denied.jpeg",
        "video_url": "/static/zom_exercises/zom_4_way_stepping_eyes_open_denied_vr_vvm.jpeg"
    },
    {
        "id": "ex_foam_reweighting",
        "category": "grounding",
        "name": "ZOM™ Sensory Reweighting Stance (Wall-Supported → Unsupported → Foam)",
        "description": "Peterka dynamic reweighting progression from wall-supported firm stance to unsupported stance and compliant foam pad (Eyes Open, then 0.0 Lux Pitch-Black Mask with Eyes Open).",
        "default_dosage": "3 sets x 30 seconds",
        "frequency": "2x daily",
        "position": "Standing Neutral (p11)",
        "surface": "Firm Floor → Balance Foam Pad",
        "target_condition": ["PPPD", "Vestibular Hypofunction", "MdDS"],
        "image_url": "/static/zom_exercises/v2_s4_standing_without_support.jpeg",
        "video_url": "/static/zom_exercises/zom_rg_01_corner_standing_unsupported_0lux.jpg"
    },
    {
        "id": "ex_tandem_weightshift",
        "category": "grounding",
        "name": "ZOM™ Tandem Stance, Tandem Walking (Fwd/Bwd) & Single-Leg Stance",
        "description": "Narrow-base otolithic calibration: Tandem stance with 7 Head Positions, 5-step forward/backward tandem walking, and 5-second Single-Leg Stance holds.",
        "default_dosage": "2 sets x 30–45 seconds each leg",
        "frequency": "1x - 2x daily",
        "position": "Tandem & Single-Leg Stance",
        "surface": "Firm Surface (Kitchen Counter / Corner Nearby)",
        "target_condition": ["PPPD", "Vestibular Hypofunction", "Sports Performance"],
        "image_url": "/static/zom_exercises/zom_standing_tandem_eyes_open_7_head_positions.jpeg",
        "video_url": "/static/zom_exercises/zom_standing_single_leg_stance_eyes_open_5_seconds.jpeg"
    },
    {
        "id": "ex_zom_0lux_plank_shoulder_taps_7_head",
        "category": "grounding",
        "name": "ZOM™ 0.0 Lux High Plank Alternating Shoulder Taps (7 Head Positions)",
        "description": "High push-up/plank on firm mat wearing 3D concave 0.0 Lux blackout mask (both eyes gently open): perform 5 slow alternating opposite-shoulder touches sequentially across all 7 Head Positions to force closed-chain somatosensory-vestibular reweighting.",
        "default_dosage": "5 shoulder touches x all 7 Head Positions (1 round)",
        "frequency": "1x - 2x daily",
        "position": "High Plank / Push-Up (or Incline Countertop Regression)",
        "surface": "Firm Floor Mat",
        "target_condition": ["PPPD", "MdDS", "Post-Concussion"],
        "image_url": "/static/zom_exercises/zom_plank_shoulder_taps_7_head_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_plank_shoulder_taps_7_head_0lux.jpg"
    },
    {
        "id": "ex_zom_0lux_modified_plank_holds_7_head",
        "category": "grounding",
        "name": "ZOM™ 0.0 Lux Modified Plank & Push-Up Grounding Holds (7 Head Positions)",
        "description": "Forearms-and-knees Modified Plank or hands-and-knees Modified Push-Up inside 0.0 Lux concave blackout mask (eyes open, slow nasal breathing): hold each of the 7 Head Positions for 5 calm seconds to consolidate unbraced axial mechanoreceptor trust.",
        "default_dosage": "1–2 sets x 35 seconds (7 Head Positions x 5s)",
        "frequency": "1x - 2x daily",
        "position": "Modified Forearm Plank / Modified Push-Up",
        "surface": "Firm Floor Mat",
        "target_condition": ["PPPD", "MdDS", "Post-Concussion"],
        "image_url": "/static/zom_exercises/zom_modified_plank_pushup_holds_7_head_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_modified_plank_pushup_holds_7_head_0lux.jpg"
    },
    {
        "id": "ex_zom_0lux_birddog_quadruped",
        "category": "grounding",
        "name": "ZOM™ 0.0 Lux Contralateral Bird-Dogs → Quadruped 7-Head Reset",
        "description": "In total 0.0 Lux darkness (both eyes gently open), extend opposite arm forward and opposite leg straight back to horizontal (3–5s holds x 5–6 pairs), followed by all-fours Quadruped holds across all 7 Head Positions x 5s.",
        "default_dosage": "5–6 Bird-Dog pairs + 7 Head Positions x 5s",
        "frequency": "1x - 2x daily",
        "position": "Quadruped / Contralateral Bird-Dog",
        "surface": "Firm Floor Mat",
        "target_condition": ["PPPD", "MdDS", "Post-Concussion"],
        "image_url": "/static/zom_exercises/zom_birddog_quadruped_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_birddog_quadruped_0lux.jpg"
    },
    {
        "id": "ex_zom_0lux_half_kneeling_pad_7_head",
        "category": "grounding",
        "name": "ZOM™ 0.0 Lux Half-Kneeling Right & Left on Soft Knee Pad (7 Head Positions)",
        "description": "Positioned beside a clear wall or bed with bottom knee on a soft foam pad inside 0.0 Lux mask (eyes open): hold all 7 Head Positions x 5s with Right foot forward, then switch to Left foot forward.",
        "default_dosage": "1–2 sets x 35s per side (7 Head Positions x 5s)",
        "frequency": "1x - 2x daily",
        "position": "Half-Kneeling Right & Left",
        "surface": "Soft Foam Pad / Pillow Beside Safety Wall",
        "target_condition": ["PPPD", "MdDS", "Vestibular Hypofunction", "Post-Concussion"],
        "image_url": "/static/zom_exercises/zom_half_kneeling_pad_7_head_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_half_kneeling_pad_7_head_0lux.jpg"
    },
    {
        "id": "ex_zom_0lux_supine_roll_to_wall_stand",
        "category": "grounding",
        "name": "ZOM™ 0.0 Lux Supine → Prone Roll → Wall-Adjacent Stand (Light Fingertip Touch)",
        "description": "Full 360° developmental righting transition in 0.0 Lux mask (eyes open): start supine parallel to clear wall → roll onto stomach → stand up beside wall placing one feather-light fingertip touch on wall for 5 calm seconds → return to supine (2x Right, 2x Left + 60s supine washout).",
        "default_dosage": "2 reps rolling Right + 2 reps rolling Left + 60s Supine Washout",
        "frequency": "1x - 2x daily",
        "position": "Supine → Prone → Standing Beside Wall → Supine",
        "surface": "Floor Mat Parallel to Smooth Unobstructed Wall",
        "target_condition": ["PPPD", "MdDS", "Post-Concussion"],
        "image_url": "/static/zom_exercises/zom_supine_roll_to_wall_stand_0lux.jpg",
        "video_url": "/static/zom_exercises/zom_supine_roll_to_wall_stand_0lux.jpg"
    },

    # ==========================================================================
    # 2. OCULOMOTOR SUBSTITUTION TRAINERS (SMOOTH PURSUIT, SACCADIC, ANTI-SACCADE)
    # ==========================================================================
    {
        "id": "ex_smooth_pursuit_substitution",
        "category": "oculomotor_substitution",
        "name": "Smooth Pursuit Substitution Digital Trainer (/vest-train/sp-sub-train/)",
        "description": "Interactive 2D kinetic pursuit trainer optimizing slow-phase foveal tracking and floccular/ventral-vermal GABA-A oculomotor stability without catch-up saccades.",
        "default_dosage": "3 sets x 45 seconds at sub-saccadic velocity",
        "frequency": "2x daily",
        "position": "Supine, Seated Firm, or Standing",
        "surface": "Firm",
        "target_condition": ["BVH", "PPPD", "Post-Concussion", "MdDS"],
        "image_url": "/static/zom_exercises/zom_vision_fixed_training_pre.jpg",
        "video_url": "https://zero-out-method.com/vest-train/sp-sub-train/index.html"
    },
    {
        "id": "ex_saccadic_substitution",
        "category": "oculomotor_substitution",
        "name": "Saccadic Substitution Digital Trainer (/vest-train/sac-sub-train/)",
        "description": "Trains rapid, anticipatory covert and overt compensatory saccades between calibrated targets to substitute for reduced peripheral VOR slow-phase gain.",
        "default_dosage": "3 sets x 60 seconds (Horizontal & Vertical)",
        "frequency": "2x - 3x daily",
        "position": "Seated or Standing",
        "surface": "Firm",
        "target_condition": ["BVH", "Unilateral Vestibular Hypofunction", "Oscillopsia"],
        "image_url": "/static/zom_exercises/hart_chart_4_letter_groups.png",
        "video_url": "https://zero-out-method.com/vest-train/sac-sub-train/index.html"
    },
    {
        "id": "ex_anti_saccade_trainer",
        "category": "oculomotor_substitution",
        "name": "Anti-Saccade Frontal Inhibitory Reflex Engine (/vest-train/sqw-train/)",
        "description": "Strengthens Frontal Eye Field (FEF) and Omnipause Neuron inhibitory gating by redirecting gaze opposite to peripheral flashes; suppresses square-wave jerks.",
        "default_dosage": "2–3 bouts x 20 trials",
        "frequency": "1x - 2x daily",
        "position": "Seated Firm",
        "surface": "Firm Chair",
        "target_condition": ["Post-Concussion", "PPPD", "MdDS", "Square-Wave Jerks"],
        "image_url": "/static/zom_exercises/concentric_circles.png",
        "video_url": "https://zero-out-method.com/vest-train/sqw-train/sw_smart/antisaccade.html"
    },
    {
        "id": "ex_step_ramp_pursuit",
        "category": "oculomotor_substitution",
        "name": "Rashbass Step-Ramp Foveal Pursuit Engine (/vest-train/sqw-train/)",
        "description": "Calibrated step-displacement + constant velocity ramp trainer isolating pure smooth pursuit initiation without initial saccadic intrusion.",
        "default_dosage": "2 sets x 45 seconds",
        "frequency": "1x - 2x daily",
        "position": "Seated Firm",
        "surface": "Firm Chair",
        "target_condition": ["Post-Concussion", "Vestibular Migraine", "Central Ataxia"],
        "image_url": "/static/zom_exercises/edtrs_chart_for_hep.jpeg",
        "video_url": "https://zero-out-method.com/vest-train/sqw-train/sw_smart/step-ramp-pursuit.html"
    },

    # ==========================================================================
    # 3. GAZE STABILIZATION, VOR x1/x2, VOR CANCELLATION & uHIT
    # ==========================================================================
    {
        "id": "ex_vor_x1_horizontal",
        "category": "gaze_stability",
        "name": "VOR x1 Horizontal Gaze Stabilization Trainer (/vest-train/vor-train/)",
        "description": "Fixate eyes on stationary central target at arm's length / 90cm while rotating head ~15° left and right within pain-free range keeping target crisp.",
        "default_dosage": "3 sets x 45–60 seconds",
        "frequency": "3x daily",
        "position": "Sitting or Safe Corner Standing",
        "surface": "Firm",
        "target_condition": ["Vestibular Hypofunction", "BVH", "PPPD", "Post-Concussion"],
        "image_url": "/static/zom_exercises/edtrs_chart_for_hep.jpeg",
        "video_url": "https://zero-out-method.com/vest-train/vor-train/"
    },
    {
        "id": "ex_vor_x1_vertical",
        "category": "gaze_stability",
        "name": "VOR x1 Vertical Pitch Gaze Stabilization (/vest-train/vor-train/)",
        "description": "Fixate on stationary central target while nodding head gently up and down (~15°) in the sagittal plane without target blur or cervical bracing.",
        "default_dosage": "3 sets x 45 seconds",
        "frequency": "2x daily",
        "position": "Sitting or Standing",
        "surface": "Firm",
        "target_condition": ["Vestibular Hypofunction", "PPPD", "Post-Concussion"],
        "image_url": "/static/zom_exercises/hart_chart_4_letter_groups.png",
        "video_url": "https://zero-out-method.com/vest-train/vor-train/"
    },
    {
        "id": "ex_vor_cancellation",
        "category": "gaze_stability",
        "name": "VOR Cancellation & Floccular Suppression Trainer (/vest-train/sqw-train/)",
        "description": "En-bloc head and target synchronous tracking that recruits cerebellar floccular Purkinje GABAergic inhibition over the VOR reflex arc.",
        "default_dosage": "3 sets x 45 seconds",
        "frequency": "2x daily",
        "position": "Seated or Standing Feet Shoulder-Width",
        "surface": "Firm",
        "target_condition": ["PPPD", "MdDS", "Post-Concussion", "Vestibular Migraine"],
        "image_url": "/static/zom_exercises/concentric_circles.png",
        "video_url": "https://zero-out-method.com/vest-train/sqw-train/sw/vor-cancellation.html"
    },
    {
        "id": "ex_uhit_head_impulse",
        "category": "gaze_stability",
        "name": "Unilateral Head Impulse (uHIT / IVA) Adaptation Engine (/vest-train/uhit-train/)",
        "description": "Incremental VOR adaptation across Horizontal, Vertical, LARP 45°, and RALP 45° canal planes with dark return intervals.",
        "default_dosage": "3 sets x 15 impulses toward hypofunctional side",
        "frequency": "2x daily",
        "position": "Seated at 90cm from Screen",
        "surface": "Firm Chair",
        "target_condition": ["Unilateral Vestibular Hypofunction", "BVH", "Vestibular Neuritis"],
        "image_url": "/static/zom_exercises/metronome_conversion_2024.jpg",
        "video_url": "https://zero-out-method.com/vest-train/uhit-train/index.html"
    },

    # ==========================================================================
    # 4. CERVICO-OCULAR, 7 HEAD POSITIONS & JPE / CPI
    # ==========================================================================
    {
        "id": "ex_zom_7_head_positions",
        "category": "cervico_ocular",
        "name": "ZOM™ 7 Head Positions Protocol (Static 5s Holds & Dynamic 40 BPM)",
        "description": "Execute Neutral, Pitch Up, Pitch Down, Yaw Right, Yaw Left, Roll Right, and Roll Left (5-count holds x 1–2 sets) inside the 0.0 Lux Wash-Øut Mask™ (eyes open) across postures.",
        "default_dosage": "1–2 sets x 7 positions x 5-second holds (35–70s/station)",
        "frequency": "1x - 2x daily",
        "position": "Top-Down Reverse Grounding or Developmental Sequence",
        "surface": "Firm Floor / Chair / Foam",
        "target_condition": ["MdDS", "PPPD", "Cervicogenic Dizziness", "Post-Concussion"],
        "image_url": "/static/zom_exercises/7_head_positions_static_dynamic_40_bpm.jpeg",
        "video_url": "/static/zom_exercises/7_head_positions_vr_goggles_destek_v5.jpeg"
    },
    {
        "id": "ex_jpe_laser_recalibration",
        "category": "cervico_ocular",
        "name": "Cervical Joint Position Error (JPE) Digital Bullseye Trainer (/vest-train/jpe-train/)",
        "description": "Head-mounted laser calibration at 90cm measuring and retraining cervico-ocular neutral realignment across yaw, pitch, and diagonal planes.",
        "default_dosage": "10 repetitions per direction (Left, Right, Up, Down)",
        "frequency": "1x daily",
        "position": "Sitting Upright (p9)",
        "surface": "Firm Chair",
        "target_condition": ["Cervicogenic Dizziness", "PPPD", "Post-Concussion / Whiplash"],
        "image_url": "/static/zom_exercises/7_head_poisitions_women.png",
        "video_url": "https://zero-out-method.com/vest-train/jpe-train/index.html"
    },
    {
        "id": "ex_cpi_proprioceptive",
        "category": "cervico_ocular",
        "name": "Cervical-Proprioceptive Integration (CPI) Release (/vest-train/cpi-train/)",
        "description": "Gentle suboccipital release and isometric cervical grounding paired with diagonal gaze holds to eliminate defensive neck co-contraction ('biomechanical static').",
        "default_dosage": "5 reps x 10-second hold",
        "frequency": "2x daily",
        "position": "Supine or Sitting",
        "surface": "Firm Mat",
        "target_condition": ["MdDS", "PPPD", "Post-Concussion"],
        "image_url": "/static/zom_exercises/7_head_poisitions_men.png",
        "video_url": "https://zero-out-method.com/vest-train/cpi-train/index.html"
    },

    # ==========================================================================
    # 5. BINOCULAR VERGENCE, BROCK STRING & ROD-AND-FRAME (SVV)
    # ==========================================================================
    {
        "id": "ex_brock_string",
        "category": "vergence",
        "name": "ZOM™ Brock String Binocular Convergence Brake (/vest-train/brock-train/)",
        "description": "Near-middle-far bead vergence fixation verifying 'X' physiological diplopia; engages central convergence to shorten the Velocity Storage time constant via floccular GABA-A braking.",
        "default_dosage": "3–5 minutes controlled bead holds",
        "frequency": "2x daily & PRN as 30s VSI brake",
        "position": "Sitting or Standing",
        "surface": "Firm",
        "target_condition": ["MdDS", "PPPD", "Post-Concussion", "Convergence Insufficiency"],
        "image_url": "/static/zom_exercises/zom_brock_string_sitting.jpeg",
        "video_url": "https://zero-out-method.com/vest-train/brock-train/index.html"
    },
    {
        "id": "ex_rod_and_frame_svv",
        "category": "vergence",
        "name": "Rod and Frame Subjective Visual Vertical (SVV) Suite (/vest-train/rod-frame/)",
        "description": "Recalibrates utricular graviceptive verticality and breaks visual frame dependency across Desktop 2D (rf), Smartphone (rf_smart), and Meta Quest VR (rf_vr).",
        "default_dosage": "10 alignment trials across tilted frame angles",
        "frequency": "1x daily",
        "position": "Seated Upright Neutral Head",
        "surface": "Firm Chair",
        "target_condition": ["PPPD", "Visual Dependency", "Utricular Otolith Dysfunction", "MdDS"],
        "image_url": "/static/zom_exercises/zom_magnocellualr.jpeg",
        "video_url": "https://zero-out-method.com/vest-train/rod-frame/index.html"
    },

    # ==========================================================================
    # 6. OPTOKINETIC GENERATORS, CENTRAL TUNNEL GAZE HOLD™ & VVM
    # ==========================================================================
    {
        "id": "ex_opk_microdose",
        "category": "optokinetic",
        "name": "The Zero Øut Method™ 6DoF Optokinetic Generator (PPPD & MdDS Clinical Suite)",
        "description": "Calibrated low-lux 3D random-dot optokinetic flow across 12–16 eigenvectors with static Earth-Fixed Reticle gaze clamping, Pure Vection Wave™, and 0.0 Lux dark washout.",
        "default_dosage": "Clinician-titrated micro-doses (20–30s exposure + 45–60s dark washout)",
        "frequency": "1x - 2x daily per clinician parameters",
        "position": "Supine (p1) progressing ontogenetically",
        "surface": "Firm Floor / Mat",
        "target_condition": ["MdDS", "PPPD", "Visual Motion Sensitivity"],
        "image_url": "/static/zom_exercises/zom_vision_vr_training.jpg",
        "video_url": "https://zero-out-method.com/pppd/"
    },
    {
        "id": "ex_central_tunnel_gaze_hold",
        "category": "optokinetic",
        "name": "The Central Tunnel Gaze Hold™ (15° Parafoveal Dot Aperture)",
        "description": "Stationary 1° central reticle inside a feathered 15° moving dot window on a 100% pitch-black background; drives active floccular GABAergic fixation suppression with zero peripheral nausea.",
        "default_dosage": "3 sets x 30–45 seconds (50cm viewing distance)",
        "frequency": "1x - 2x daily",
        "position": "Seated Firm Support → Narrow Stance",
        "surface": "Firm Chair / Floor",
        "target_condition": ["PPPD", "MdDS", "Vestibular Migraine", "Visual Snow Syndrome"],
        "image_url": "/static/zom_exercises/pppd_short_field_opk_training.jpeg",
        "video_url": "/static/zom_exercises/zom_what_is_vection.jpg"
    },
    {
        "id": "ex_dynamic_visual_grocery",
        "category": "optokinetic",
        "name": "ZOM™ Visual Vertigo & Weight-Shifting VVM Integration",
        "description": "Controlled forward/lateral weight shifting and 360° CW/CCW turning across Eyes Open, Vision Denied, and graded VR visual flow for real-world grocery/crowd carryover.",
        "default_dosage": "2 sets x 60 seconds",
        "frequency": "1x - 2x daily",
        "position": "Standing Dynamic",
        "surface": "Firm → Foam",
        "target_condition": ["PPPD", "Visual Vertigo", "MdDS"],
        "image_url": "/static/zom_exercises/zom_weight_shifting_fwd_side_eyes_open_denied_vr_vvm.jpeg",
        "video_url": "/static/zom_exercises/zom_turning_in_place_cw_ccw_eyes_open_denied_vr_vvm.jpeg"
    },

    # ==========================================================================
    # 7. AUTONOMIC, WASHOUT & MAYER WAVE RESET
    # ==========================================================================
    {
        "id": "ex_mayer_wave_478",
        "category": "autonomic",
        "name": "4-7-8 Mayer Wave Parasympathetic Breathing + Isometric Floor Press",
        "description": "Inhale 4s through nose, hold 7s, exhale 8s while gently pressing heels/sacrum/scapulae 20% into the floor inside 0.0 Lux darkness to suppress cortisol and unlock cerebellar LTD.",
        "default_dosage": "4 to 8 breath cycles pre-session, during washout, and before bed",
        "frequency": "2x - 3x daily & PRN",
        "position": "Supine (p1) or Seated Supported",
        "surface": "Firm Mat / Bed",
        "target_condition": ["MdDS", "PPPD", "Post-Concussion", "Autonomic Hyperarousal"],
        "image_url": "/static/zom_exercises/pppd_blackout.jpeg",
        "video_url": "https://balance.zero-out-method.com/som-track/"
    },
    {
        "id": "ex_binaural_432hz",
        "category": "autonomic",
        "name": "432 Hz Solfeggio & Acoustic Vagal Calming Immersion",
        "description": "Calibrated harmonic audio immersion during evening supine grounding to quiet locus coeruleus sympathetic firing.",
        "default_dosage": "5–10 minutes during evening grounding",
        "frequency": "1x daily (Evening)",
        "position": "Supine / Reclined",
        "surface": "Mat / Bed",
        "target_condition": ["MdDS", "PPPD", "Tinnitus"],
        "image_url": "/static/zom_exercises/autonimic_de_escalation_and_washout_periods_in_mal_de_debarquement_syndrome.jpg",
        "video_url": "https://balance.zero-out-method.com/som-track/"
    }
]

CLINICAL_PRESET_PROTOCOLS = {
    "Reverse_Grounding_Month1": {
        "title": "ZOM™ Month 1 Top-Down Reverse Grounding Without Vision (9 Stations • 0.0 Lux Mask)",
        "description": "Top-down somatosensory-vestibular conditioning (Standing → Floor Zero) with 3D concave 0.0 Lux mask (eyes open) and 7 Head Positions; safe preparatory foundation prior to benzodiazepine taper / Optokinetics.",
        "exercises": [
            {"exercise_id": "ex_rg_01_corner_standing", "custom_dosage": "1 Set: 7 Head Positions x 5s (Safe Corner)", "notes": "Eyes gently OPEN in 0.0 Lux mask; compare Weighted vs. Unweighted."},
            {"exercise_id": "ex_rg_02_wall_standing", "custom_dosage": "1 Set: 7 Head Positions x 5s (Back to Wall)", "notes": "Light upper-back wall contact."},
            {"exercise_id": "ex_rg_03_chair_sitting", "custom_dosage": "1 Set: 7 Head Positions x 5s (Sturdy Armchair)", "notes": "Never use a rolling chair; feet flat, hands on armrests (progress to unsupported)."},
            {"exercise_id": "ex_rg_04_half_kneeling", "custom_dosage": "1 Set Each Side: 7 Head Positions x 5s", "notes": "Thick soft pillow/foam pad under bottom knee next to wall."},
            {"exercise_id": "ex_rg_05_tall_kneeling", "custom_dosage": "1 Set: 7 Head Positions x 5s (Wide Knees)", "notes": "Both knees on soft pad beside safety wall."},
            {"exercise_id": "ex_rg_06_countertop_pushup", "custom_dosage": "1 Set: 7 Head Positions x 5s (Incline Plank)", "notes": "Hands shoulder-width on sturdy countertop."},
            {"exercise_id": "ex_rg_07_quadruped", "custom_dosage": "1 Set: 7 Head Positions x 5s (All Fours)", "notes": "Hands under shoulders, knees under hips on mat."},
            {"exercise_id": "ex_rg_08_modified_plank", "custom_dosage": "1 Set: 7 Head Positions x 5s (Elbows & Knees)", "notes": "Supported low center of gravity."},
            {"exercise_id": "ex_rg_09_floor_zero", "custom_dosage": "30s Prone → 30s R Side → 30s L Side → 2–3m Supine", "notes": "Remove ankle weights to feel unweighted kinesthetic aftereffect; 4s in / 6s out nasal breathing."}
        ]
    },
    "PPPD": {
        "title": "PPPD Ground-Up Praxia, Central Tunnel & Reweighting Protocol",
        "description": "Sub-symptom-threshold ontogenetic transitions, floccular gaze clamping, and Peterka somatosensory reweighting.",
        "exercises": [
            {"exercise_id": "ex_zom_supine_to_sit_recovery", "custom_dosage": "5 slow 'Snail & Feather' transitions (2x/day)", "notes": "Move smoothly below symptom threshold without neck bracing."},
            {"exercise_id": "ex_zom_sit_to_stand", "custom_dosage": "2 sets x 5 slow transitions (2x/day)", "notes": "Keep vision soft; feel even foot pressure."},
            {"exercise_id": "ex_central_tunnel_gaze_hold", "custom_dosage": "3 sets x 30s at 50cm (1x–2x/day)", "notes": "Lock eyes on center target; let dots blur."},
            {"exercise_id": "ex_brock_string", "custom_dosage": "3–5 minutes daily", "notes": "Verify X intersection at each bead."},
            {"exercise_id": "ex_mayer_wave_478", "custom_dosage": "6 breath cycles post-session & bedtime", "notes": "Suppress threat alarm and cortisol."}
        ]
    },
    "MdDS": {
        "title": "MdDS 6DoF State-Space Degaussing & Reverse Grounding Protocol",
        "description": "Ontogenetic floor pinning paired with calibrated 3D multi-vector vection, active 0.0 Lux washout, and 7 Head Positions.",
        "exercises": [
            {"exercise_id": "ex_p1_grounding", "custom_dosage": "60s pre-set + 60s active dark washout", "notes": "Eyes wide open in 0.0 Lux Wash-Øut Mask™ with 20% heel/sacral press."},
            {"exercise_id": "ex_opk_microdose", "custom_dosage": "20–25s micro-doses per prescribed vector", "notes": "100% static reticle lock; zero saccadic stripe-chasing."},
            {"exercise_id": "ex_zom_7_head_positions", "custom_dosage": "1–2 sets x 5s holds across Reverse Grounding stations", "notes": "Top-down decompression ending in Supine rest."},
            {"exercise_id": "ex_brock_string", "custom_dosage": "30–60s PRN convergence brake", "notes": "Shortens VSI time constant on demand."},
            {"exercise_id": "ex_mayer_wave_478", "custom_dosage": "3–6 cycles during washout & bedtime", "notes": "Unblocks cerebellar LTD consolidation."}
        ]
    },
    "Vestibular Hypofunction": {
        "title": "Vestibular Hypofunction VOR, uHIT & Substitution Protocol",
        "description": "VOR gain adaptation, saccadic/pursuit substitution, and eyes-open darkness somatosensory balance training.",
        "exercises": [
            {"exercise_id": "ex_vor_x1_horizontal", "custom_dosage": "4 sets x 60 seconds (3x/day)", "notes": "Keep letter sharp; ~15° gentle head rotation."},
            {"exercise_id": "ex_saccadic_substitution", "custom_dosage": "3 sets x 60 seconds (2x/day)", "notes": "Anticipatory covert/overt target locks."},
            {"exercise_id": "ex_smooth_pursuit_substitution", "custom_dosage": "3 sets x 45 seconds (2x/day)", "notes": "Smooth foveal tracking."},
            {"exercise_id": "ex_zom_marching_4way_stepping", "custom_dosage": "2 sets x 60s in safe corner", "notes": "Progress from Vision Stable to Vision Denied."}
        ]
    },
    "Post-Concussion": {
        "title": "Post-Concussion Cervico-Ocular, Vergence & Autonomic Pacing Suite",
        "description": "Sub-threshold JPE/CPI cervical realignment, Brock string vergence, anti-saccade control, and vagal pacing.",
        "exercises": [
            {"exercise_id": "ex_jpe_laser_recalibration", "custom_dosage": "8 reps per direction (1x/day)", "notes": "Recalibrate cervical neutral bullseye."},
            {"exercise_id": "ex_cpi_proprioceptive", "custom_dosage": "5 reps x 10s hold (2x/day)", "notes": "Release suboccipital guarding."},
            {"exercise_id": "ex_brock_string", "custom_dosage": "3 minutes max below headache threshold", "notes": "Stop immediately if eye strain rises."},
            {"exercise_id": "ex_anti_saccade_trainer", "custom_dosage": "2 sets x 15 trials", "notes": "Frontal inhibitory oculomotor control."}
        ]
    }
}
