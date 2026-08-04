
from ableton.v3.control_surface.components import ClipSlotComponent as ClipSlotComponentBase

from ableton.v3.live import liveobj_valid

import logging
log = logging.getLogger(__name__)


class ClipSlotComponent(ClipSlotComponentBase):

    def _update_launch_button_color(self):

        slot = self._clip_slot if liveobj_valid(self._clip_slot) else None

        can_play = slot and getattr(slot, "controls_other_clips", False)
        does_or_will_play = slot and can_play and (slot.is_playing or slot.is_triggered)
        is_filled = self._has_clip() or can_play

        element = self.launch_button._control_element

        if slot and element is not None:
            track = slot.canonical_parent

            if slot.has_stop_button:
                
                if is_filled:
                    element.set_display_name("\\r")
                elif track.can_be_armed and track.arm:
                    element.set_display_name("\\c")
                else:
                    element.set_display_name("\\s")
            else:
                element.set_display_name("")

            if is_filled:
                element.set_background_color(slot.clip.color_index)
            else:
                element.set_background_color(69)

            element.send_value(127 if does_or_will_play else 0)




