def create_mappings(control_surface):

    return {
        "Transport": {
            'play_button': "switch_e",
            'stop_button': "switch_f",
        },
        "Recording": {
            'arrangement_record_button': "switch_g"
        },

        "Session": {
            # A 2D list creates a 2-row x 3-column Session Ring
            "clip_launch_buttons": "clip_launch_matrix"
        },
    }