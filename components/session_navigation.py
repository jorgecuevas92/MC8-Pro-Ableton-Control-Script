from ableton.v3.control_surface.components import SessionNavigationComponent as SessionNavigationComponentBase
from ableton.v3.base import depends

import logging
log = logging.getLogger(__name__)

class SessionNavigationComponent(SessionNavigationComponentBase):
    @depends(session_ring=None)
    def __init__(self, session_ring=None, respect_borders=False, snap_track_offset=False, *a, **k):
        super().__init__(session_ring=session_ring, respect_borders=respect_borders, snap_track_offset=snap_track_offset, *a, **k)
        self._session_ring = session_ring
        self._respect_borders = respect_borders
        self._page_up_element = None
        self._page_down_element = None
        self._top_scene_slot = self.register_slot(None, self._on_top_scene_triggered, "is_triggered")
        self._bottom_scene_slot = self.register_slot(None, self._on_bottom_scene_triggered, "is_triggered")

    def set_page_up_button(self, button):
        super().set_page_up_button(button)
        self._page_up_element = button
        if button is not None:
            button.suppress_set_light(True)
        self._update_switch_p_display()
        self._update_page_up_led()

    def set_page_down_button(self, button):
        super().set_page_down_button(button)
        self._page_down_element = button
        if button is not None:
            button.suppress_set_light(True)
        self._update_switch_l_display()
        self._update_page_down_led()

    def set_page_left_button(self, button):
        super().set_page_left_button(button)
        if button is not None:
            button.suppress_set_light(True)
        self._update_switch_p_display()

    def set_page_right_button(self, button):
        super().set_page_right_button(button)
        if button is not None:
            button.suppress_set_light(True)
        self._update_switch_l_display()

    def _update_vertical(self):
        super()._update_vertical()
        self._reassign_scene_slots()
        self._update_switch_p_display()
        self._update_switch_l_display()

    def _update_horizontal(self):
        super()._update_horizontal()
        self._update_switch_p_display()
        self._update_switch_l_display()

    def _reassign_scene_slots(self):
        scenes = self.song.scenes
        scene_offset = self._session_ring.scene_offset
        self._top_scene_slot.subject = scenes[scene_offset] if scene_offset < len(scenes) else None
        self._bottom_scene_slot.subject = scenes[scene_offset + 1] if scene_offset + 1 < len(scenes) else None
        self._update_page_up_led()
        self._update_page_down_led()

    def _on_top_scene_triggered(self):
        self._update_page_up_led()

    def _on_bottom_scene_triggered(self):
        self._update_page_down_led()

    def _update_page_up_led(self):
        if self._page_up_element is None:
            return
        scene = self._top_scene_slot.subject
        is_triggered = scene is not None and scene.is_triggered
        self._page_up_element._do_send_value(127 if is_triggered else 0)

    def _update_page_down_led(self):
        if self._page_down_element is None:
            return
        scene = self._bottom_scene_slot.subject
        is_triggered = scene is not None and scene.is_triggered
        self._page_down_element._do_send_value(127 if is_triggered else 0)

    def _can_scroll_up(self):
        offset = self._session_ring.scene_offset
        return offset > 0

    def _can_scroll_down(self):
        max_offset = len(self._session_ring.scenes_to_use()) - (self._session_ring.num_scenes if self._respect_borders else 1)
        return self._session_ring.scene_offset < max_offset

    def _can_scroll_left(self):
        return self._session_ring.track_offset > 0

    def _can_scroll_right(self):
        max_offset = len(self._session_ring.tracks_to_use()) - (self._session_ring.num_tracks if self._respect_borders else 1)
        return self._session_ring.track_offset < max_offset

    def _update_switch_p_display(self):
        if self._page_up_element is None:
            return
        up_char = "^" if self._can_scroll_up() else " "
        left_char = "[<]" if self._can_scroll_left() else " "
        self._page_up_element.set_display_name(f"{up_char} {left_char} (=>)")
        self._page_up_element.set_background_color(69)

    def _update_switch_l_display(self):
        if self._page_down_element is None:
            return
        down_char = "v" if self._can_scroll_down() else " "
        right_char = "[>]" if self._can_scroll_right() else " "
        self._page_down_element.set_display_name(f"{down_char} {right_char} (=>)")
        self._page_down_element.set_background_color(69)