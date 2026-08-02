
from ableton.v3.control_surface.components import ClipSlotComponent as ClipSlotComponentBase

from ableton.v3.live import liveobj_valid

import logging
log = logging.getLogger(__name__)


class ClipSlotComponent(ClipSlotComponentBase):

    def _update_launch_button_color(self):

        is_slot = liveobj_valid(self._clip_slot)
        can_play = is_slot and getattr(self._clip_slot, "controls_other_clips", False)
        is_filled = self._has_clip() or can_play

        element = self.launch_button._control_element

        if is_slot and element is not None:
            track = self._clip_slot.canonical_parent

            if is_filled:
                 element.set_display_name("\\r")
            elif track.can_be_armed and track.arm:
                element.set_display_name("\\c")
            elif self._clip_slot.has_stop_button:
                element.set_display_name("\\s")
            else:
                element.set_display_name("")

            if is_filled:
                element.set_background_color(self._clip_slot.clip.color_index)
                element._do_send_value(127 if self._clip_slot.is_playing else 0)
            else:
                element.set_background_color(69)
                element._do_send_value(0)




