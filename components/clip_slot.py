
from ableton.v3.control_surface.components import ClipSlotComponent as ClipSlotComponentBase

from ableton.v3.live import liveobj_valid

import logging
log = logging.getLogger(__name__)

class ClipSlotComponent(ClipSlotComponentBase):

    def _update_launch_button_color(self):
        slot = self._clip_slot if liveobj_valid(self._clip_slot) else None
        element = self.launch_button._control_element
        if slot is None or element is None:
            return

        track = slot.canonical_parent
        has_clip = self._has_clip()
        is_group_slot = getattr(slot, "controls_other_clips", False)
        is_filled = has_clip or is_group_slot
        does_or_will_play = slot.is_playing or slot.is_triggered

        if slot.has_stop_button:
            if is_filled:
                element.set_display_name("\\r")
            elif track.can_be_armed and track.arm:
                element.set_display_name("\\c")
            else:
                element.set_display_name("\\s")
        else:
            element.set_display_name("")

        if has_clip:
            element.set_background_color(slot.clip.color_index)
        elif is_group_slot:
            element.set_background_color(track.color_index)
        else:
            element.set_background_color(70)

        element.send_value(127 if does_or_will_play else 0)




