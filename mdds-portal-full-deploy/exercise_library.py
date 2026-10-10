"""
THE ZERO ØUT METHOD™ CLINICAL EXERCISE MASTER LIBRARY
Comprehensive Prescribable Vestibular & Neuro-Somatic Home Exercise Protocols
Author: Brian Werner, PT, MPT
Copyright © 2026 Brian Werner, PT, MPT. All Rights Reserved. Patent Pending.
"""

CLINICAL_EXERCISE_CATEGORIES = {
    "grounding": {
        "title": "Reverse Grounding & Developmental Pinning (p1 - p11)",
        "icon": "fa-shoe-prints",
        "color": "emerald"
    },
    "gaze_stability": {
        "title": "Gaze Stabilization & VOR Adaptation",
        "icon": "fa-eye",
        "color": "teal"
    },
    "cervico_ocular": {
        "title": "Cervico-Ocular & Joint Position Error (JPE/CPI)",
        "icon": "fa-arrows-to-dot",
        "color": "indigo"
    },
    "vergence": {
        "title": "Binocular Vergence & Brock String",
        "icon": "fa-ellipsis",
        "color": "blue"
    },
    "optokinetic": {
        "title": "Optokinetic Flow & Dynamic Visual Habituation",
        "icon": "fa-compass",
        "color": "cyan"
    },
    "autonomic": {
        "title": "Parasympathetic & Mayer Wave Reset",
        "icon": "fa-lungs",
        "color": "purple"
    }
}

CLINICAL_EXERCISES_MASTER = [
    # 1. Grounding & Developmental Postures
    {
        "id": "ex_p1_grounding",
        "category": "grounding",
        "name": "Supine Developmental Pinning (p1 Posture)",
        "description": "Lie flat on back with knees and hips bent at 90° (feet flat or supported). Engage heel pressure and sacral grounding to flood brainstem with terrestrial stillness.",
        "default_dosage": "5 minutes immediately following OPK flow session",
        "frequency": "2x daily",
        "position": "Supine (p1)",
        "surface": "Firm Mat / Floor",
        "target_condition": ["MdDS", "PPPD", "Vestibular Hypofunction", "Post-Concussion"],
        "video_url": "https://zero-out-method.com/vest-train/grounding/"
    },
    {
        "id": "ex_foam_reweighting",
        "category": "grounding",
        "name": "Sensory Reweighting Stance (Firm to Foam)",
        "description": "Stand on high-density balance foam with narrow base of support. Maintain upright posture while shifting balance control to vestibular hardware.",
        "default_dosage": "3 sets x 30 seconds (Eyes Open, then Pitch-Black VR Goggles with Eyes Open)",
        "frequency": "2x daily",
        "position": "Standing Neutral (p11)",
        "surface": "Balance Foam Pad",
        "target_condition": ["PPPD", "Vestibular Hypofunction", "General Vestibular"],
        "video_url": "https://zero-out-method.com/vest-train/sensory-foam/"
    },
    {
        "id": "ex_tandem_weightshift",
        "category": "grounding",
        "name": "Tandem Heel-to-Toe Weight Shifting",
        "description": "Heel-to-toe stance with controlled weight shifts anteriorly and posteriorly. Calibrates sagittal otolithic surge alignment.",
        "default_dosage": "2 sets x 45 seconds each foot forward",
        "frequency": "1x daily",
        "position": "Tandem Stance",
        "surface": "Firm Surface",
        "target_condition": ["PPPD", "Vestibular Hypofunction"],
        "video_url": "https://zero-out-method.com/vest-train/tandem/"
    },

    # 2. Gaze Stabilization & VOR
    {
        "id": "ex_vor_x1_horizontal",
        "category": "gaze_stability",
        "name": "VOR x1 Horizontal Gaze Stabilization",
        "description": "Fixate eyes on a stationary business card target at arm's length. Rotate head left and right at 1.5 - 2.0 Hz while keeping target in razor-sharp focus.",
        "default_dosage": "3 sets x 60 seconds",
        "frequency": "3x daily",
        "position": "Sitting or Standing",
        "surface": "Firm",
        "target_condition": ["PPPD", "Vestibular Hypofunction", "Post-Concussion"],
        "video_url": "https://zero-out-method.com/vest-train/vor-train/"
    },
    {
        "id": "ex_vor_x1_vertical",
        "category": "gaze_stability",
        "name": "VOR x1 Vertical Gaze Stabilization",
        "description": "Fixate on stationary target while nodding head up and down in pitch axis at 1.5 - 2.0 Hz without target blurring.",
        "default_dosage": "3 sets x 45 seconds",
        "frequency": "2x daily",
        "position": "Sitting or Standing",
        "surface": "Firm",
        "target_condition": ["PPPD", "Vestibular Hypofunction", "Post-Concussion"],
        "video_url": "https://zero-out-method.com/vest-train/vor-train/"
    },
    {
        "id": "ex_vor_cancellation",
        "category": "gaze_stability",
        "name": "VOR Cancellation (Smooth Gaze Pursuit)",
        "description": "Hold thumbs together at arm's length. Move head, arms, and torso together synchronously, tracking thumbs smoothly without retinal slip.",
        "default_dosage": "3 sets x 45 seconds",
        "frequency": "2x daily",
        "position": "Standing Feet Shoulder-Width",
        "surface": "Firm",
        "target_condition": ["PPPD", "MdDS", "Post-Concussion"],
        "video_url": "https://zero-out-method.com/vest-train/vor-cancel/"
    },

    # 3. Cervico-Ocular & Joint Position Error
    {
        "id": "ex_jpe_laser_recalibration",
        "category": "cervico_ocular",
        "name": "Joint Position Error (JPE) Laser Cervical Reset",
        "description": "Head-mounted target projection at 90cm. Close eyes, rotate head 45° left/right, return to exact subjective zero bullseye, open eyes to measure error.",
        "default_dosage": "10 repetitions per direction (Left, Right, Up, Down)",
        "frequency": "1x daily",
        "position": "Sitting Upright (p9)",
        "surface": "Firm Chair",
        "target_condition": ["PPPD", "Cervicogenic Dizziness", "Post-Concussion"],
        "video_url": "https://zero-out-method.com/vest-train/jpe-train/"
    },
    {
        "id": "ex_cpi_proprioceptive",
        "category": "cervico_ocular",
        "name": "Cervical-Proprioceptive Integration (CPI) Suboccipital Release",
        "description": "Isometric suboccipital chin tuck paired with slow diagonal gaze tracking to release protective somatic cervical guarding.",
        "default_dosage": "5 reps x 10-second isometric hold",
        "frequency": "2x daily",
        "position": "Supine or Sitting",
        "surface": "Firm Mat",
        "target_condition": ["MdDS", "PPPD", "Post-Concussion"],
        "video_url": "https://zero-out-method.com/vest-train/cpi-train/"
    },

    # 4. Binocular Vergence & Brock String
    {
        "id": "ex_brock_string",
        "category": "vergence",
        "name": "Brock String Binocular Fixation & Vergence",
        "description": "10-foot string held to nose bridge with 3 colored beads (Near at 15cm, Middle at 60cm, Far at 150cm). Shift focus sequentially, verifying 'X' intersection pattern.",
        "default_dosage": "5 minutes continuous vergence jumps",
        "frequency": "2x daily",
        "position": "Sitting or Standing",
        "surface": "Firm",
        "target_condition": ["PPPD", "Post-Concussion", "Convergence Insufficiency"],
        "video_url": "https://zero-out-method.com/vest-train/brock-train/"
    },

    # 5. Optokinetic Flow & Visual Habituation
    {
        "id": "ex_opk_microdose",
        "category": "optokinetic",
        "name": "Low-Lux OPK Micro-Dosing VR Session",
        "description": "Run patient-specific VR generator module at prescribed velocity (1.0°–4.0°/s) and low lux (15%–25%) with static 3D reticle gaze lock.",
        "default_dosage": "3 tracks x 25 seconds exposure (Followed by p1 Grounding)",
        "frequency": "1x - 2x daily as prescribed",
        "position": "Supine (p1) progressing to Sitting",
        "surface": "Firm Bed / Mat",
        "target_condition": ["MdDS", "PPPD", "Visual Motion Sensitivity"],
        "video_url": "https://balance.zero-out-method.com"
    },
    {
        "id": "ex_dynamic_visual_grocery",
        "category": "optokinetic",
        "name": "Complex Visual Scene Scanning (Outward Living)",
        "description": "Walking through busy visual environment (grocery store aisle or simulated scene) using wide-angle soft focus without fixation scanning.",
        "default_dosage": "10-15 minutes structured exposure",
        "frequency": "3x - 4x weekly",
        "position": "Walking Dynamic",
        "surface": "Terrestrial",
        "target_condition": ["PPPD", "Visual Vertigo"],
        "video_url": "https://zero-out-method.com/vest-train/visual-flow/"
    },

    # 6. Autonomic & Mayer Wave Reset
    {
        "id": "ex_mayer_wave_478",
        "category": "autonomic",
        "name": "4-7-8 Mayer Wave Parasympathetic Breathing Reset",
        "description": "Inhale 4s through nose, hold 7s, exhale 8s through mouth with whoosh. Synchronizes vagal tone with 0.1 Hz Mayer blood pressure waves to disarm amygdala threat.",
        "default_dosage": "4 to 8 full breath cycles before bed and post-stimulus",
        "frequency": "2x daily & PRN during symptom flare",
        "position": "Supine (p1) or Comfortable Seated",
        "surface": "Any comfortable surface",
        "target_condition": ["MdDS", "PPPD", "Post-Concussion", "Anxiety-Mediated Dizziness"],
        "video_url": "https://balance.zero-out-method.com/som-track/"
    },
    {
        "id": "ex_binaural_432hz",
        "category": "autonomic",
        "name": "432 Hz Solfeggio Auditory Calming Immersion",
        "description": "Listen to pure 432 Hz harmonic tone in headphones during post-flow resting phase to down-regulate sympathetic locus coeruleus firing.",
        "default_dosage": "5-10 minutes during evening grounding",
        "frequency": "1x daily (Evening)",
        "position": "Supine / Reclined",
        "surface": "Bed / Recliner",
        "target_condition": ["MdDS", "PPPD"],
        "video_url": "https://balance.zero-out-method.com/som-track/"
    }
]

# Clinical Standard Preset Packages by Diagnosis
CLINICAL_PRESET_PROTOCOLS = {
    "PPPD": {
        "title": "PPPD Tier 1 Desensitization & Grounding Protocol",
        "description": "Standardized clinical home protocol designed for visual-postural decoupling, sensory reweighting, and autonomic calming.",
        "exercises": [
            {
                "exercise_id": "ex_vor_x1_horizontal",
                "custom_dosage": "3 sets x 60 seconds (2x/day)",
                "notes": "Keep target sharp; pause if dizziness exceeds 5/10."
            },
            {
                "exercise_id": "ex_foam_reweighting",
                "custom_dosage": "3 sets x 30s Eyes Open on Foam (2x/day)",
                "notes": "Focus on feet pressure; relax neck and shoulders."
            },
            {
                "exercise_id": "ex_brock_string",
                "custom_dosage": "5 minutes daily",
                "notes": "Verify X crossover at each bead without suppression."
            },
            {
                "exercise_id": "ex_p1_grounding",
                "custom_dosage": "5 minutes immediately after VR generator flow",
                "notes": "Mandatory post-stimulus grounding in supine 90/90."
            },
            {
                "exercise_id": "ex_mayer_wave_478",
                "custom_dosage": "6 breath cycles at bedtime",
                "notes": "Vagal calming reset before sleep."
            }
        ]
    },
    "MdDS": {
        "title": "MdDS 6DoF State-Space Degaussing Protocol",
        "description": "Ground-up developmental recalibration pairing low-lux multi-vector vection with strict developmental pinning.",
        "exercises": [
            {
                "exercise_id": "ex_p1_grounding",
                "custom_dosage": "5-10 minutes post-VR generator session",
                "notes": "Maintain sacral contact; let phantom rocking dissolve into floor."
            },
            {
                "exercise_id": "ex_opk_microdose",
                "custom_dosage": "3 tracks x 25s at 2.0°/s (1x/day)",
                "notes": "Lock gaze onto static 3D reticle; zero saccadic tracking."
            },
            {
                "exercise_id": "ex_cpi_proprioceptive",
                "custom_dosage": "5 reps x 10s isometric hold (2x/day)",
                "notes": "Eliminate cervical splinting and suboccipital co-contraction."
            },
            {
                "exercise_id": "ex_mayer_wave_478",
                "custom_dosage": "8 cycles post-stimulus and before bed",
                "notes": "Preserves cerebellar LTD by suppressing cortisol surges."
            }
        ]
    },
    "Vestibular Hypofunction": {
        "title": "Vestibular Hypofunction Gaze & Somatosensory Compensation",
        "description": "Aggressive VOR adaptation and sensory substitution for peripheral sensor loss.",
        "exercises": [
            {
                "exercise_id": "ex_vor_x1_horizontal",
                "custom_dosage": "4 sets x 60 seconds (3x/day)",
                "notes": "Work up to 2.0 Hz head frequency."
            },
            {
                "exercise_id": "ex_vor_x1_vertical",
                "custom_dosage": "3 sets x 45 seconds (2x/day)",
                "notes": "Maintain target clarity."
            },
            {
                "exercise_id": "ex_foam_reweighting",
                "custom_dosage": "3 sets x 30s VR Goggles Darkness (Eyes Open) on Foam (2x/day)",
                "notes": "Enhance otolithic balance reliance."
            },
            {
                "exercise_id": "ex_tandem_weightshift",
                "custom_dosage": "2 sets x 45s per leg forward (1x/day)",
                "notes": "Narrow stance balance recalibration."
            }
        ]
    },
    "Post-Concussion": {
        "title": "Post-Concussion Neuro-Metabolic Pacing & Vergence Suite",
        "description": "Graded sub-symptom threshold vergence, cervical alignment, and screen pacing.",
        "exercises": [
            {
                "exercise_id": "ex_brock_string",
                "custom_dosage": "3 minutes maximum (2x/day)",
                "notes": "Stop immediately if headache or eye strain triggers."
            },
            {
                "exercise_id": "ex_jpe_laser_recalibration",
                "custom_dosage": "8 reps per direction (1x/day)",
                "notes": "Re-align cervico-ocular joint position sense."
            },
            {
                "exercise_id": "ex_mayer_wave_478",
                "custom_dosage": "5 breath cycles every 2 hours during screen work",
                "notes": "Neuro-metabolic pacing breaks."
            }
        ]
    }
}
