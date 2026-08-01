from ableton.v3.base import depends, const
from .clip_slot import ClipSlotComponent as ClipSlotComponentBase
from ableton.v3.control_surface.controls import ButtonControl



import logging, time
log = logging.getLogger(__name__)

class SessionClipSlotComponent(ClipSlotComponentBase):

    launch_button = ButtonControl(delay_time=0.35)

    @depends(slot_focus=const(None))
    def __init__(self, slot_focus=None, *a, **k):
        super().__init__(*a, **k)
        self._slot_focus = slot_focus

    @launch_button.pressed_delayed
    def launch_button(self, button):
        self._on_long_press()

    @launch_button.released_immediately
    def launch_button(self, button):
        # released before the threshold — quick tap
        if not (self._any_modifier_pressed() or self._has_clip() or self._is_copying()):
            self._do_launch_slot()
        self._on_launch_button_pressed()
        # self._on_launch_button_released()

    @launch_button.released_delayed
    def launch_button(self, button):
        # released after a long-press already fired — nothing extra needed yet
        self._on_launch_button_released()

    def _on_long_press(self):
        if self._slot_focus is not None:
            self._slot_focus.set_focus(self._clip_slot.canonical_parent, self._clip_slot)
