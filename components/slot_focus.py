from ableton.v3.control_surface import Component
from ableton.v3.control_surface.controls import ButtonControl, control_list
from ableton.v3.base import listenable_property
from ableton.v3.base import task
from ableton.v3.live import liveobj_valid, action

from .focus_clip_slot import FocusClipSlotComponent

import logging
log = logging.getLogger(__name__)

class SlotFocusComponent(Component):
    def __init__(self, name="Slot_Focus", *a, **k):
        super().__init__(name=name, *a, **k)

        self._sysex_messenger = None
        self._session_ring = None
        self._matrix_modes = None
        self._focused_track = None
        self._focused_clip_slot = None
        self._copied_clip_slot = None

        self._focus_clip_slot = FocusClipSlotComponent(parent=self)
        self._chain_selector_slot = self.register_slot(None, self._update_chain_switches, "value")

    # Injectables
    def set_session_ring(self, session_ring):
        self._session_ring = session_ring

    def set_matrix_modes(self, matrix_modes):
        self._matrix_modes = matrix_modes

    def set_launch_button(self, button):
        self._focus_clip_slot.set_launch_button(button)

    def set_sysex_messenger(self, messenger):
        self._sysex_messenger = messenger

    stop_button = ButtonControl(color=None)
    record_button = ButtonControl(color=None)
    exit_focus_button = ButtonControl(color=None)
    exit_focus_with_copy_button = ButtonControl(color=None)
    chain_switches = control_list(ButtonControl, control_count=4)

    @exit_focus_button.pressed
    def exit_focus_button(self, _):
        self.clear_focus()

    @exit_focus_with_copy_button.pressed
    def exit_focus_with_copy_button(self, _):
        self._toggle_copy_paste()
        self.clear_focus()

    @record_button.released_immediately
    def record_button(self, _):
        if self._focused_track.can_be_armed:
            self.focused_track.arm = not self.focused_track.arm

    @record_button.pressed_delayed
    def record_button(self, _):
        if self._focused_clip_slot.has_clip:
            self.delete_focused_clip()

    @stop_button.released_immediately
    def stop_button(self, button):
        if button._double_click_context.click_count > 0:
            return
        if liveobj_valid(self._focused_track):
            self._focused_track.stop_all_clips()

    @stop_button.pressed_delayed
    def stop_button(self, _):
        self._focused_clip_slot.has_stop_button = not self._focused_clip_slot.has_stop_button

    @stop_button.double_clicked
    def stop_button(self, button):
        self._toggle_copy_paste()

    @listenable_property
    def focused_track(self):
        return self._focused_track

    @listenable_property
    def focused_clip_slot(self):
        return self._focused_clip_slot

    @chain_switches.pressed
    def chain_switches(self, button):
        index = button.index

        if index < len(self._focused_chains):
            self._select_chain(self._focused_chains[index])

    def set_focus(self, track, clip_slot):
        self._focused_track = track
        self._focused_clip_slot = clip_slot
        self.notify_focused_track()
        self.notify_focused_clip_slot()

        if clip_slot is not None:
            self._focus_clip_slot.set_clip_slot(clip_slot)

        self._rack_device = self._find_first_rack_device(track)
        self._chain_selector_macro = self._find_chain_selector_macro(self._rack_device)
        self._focused_chains = list(self._rack_device.chains[:4]) if self._rack_device else []
        self._chain_selector_slot.subject = self._chain_selector_macro

        if self._matrix_modes is not None:
            self._matrix_modes.selected_mode = "focus"

    def clear_focus(self):
        if self.focused_track.can_be_armed:
            self.focused_track.arm = False
        self._focused_track = None
        self._focused_clip_slot = None
        self.notify_focused_track()
        self.notify_focused_clip_slot()
        if self._matrix_modes is not None:
            self._matrix_modes.selected_mode = "launch"
        self._update_chain_switches()

    # ---- custom logic to fill in ----

    def _find_first_rack_device(self, track):
        for device in track.devices:
            if liveobj_valid(device) and device.can_have_chains:
                return device
        return None

    def _find_chain_selector_macro(self, rack_device):
        if rack_device and len( rack_device.parameters) > 1:
            return rack_device.parameters[1]
        return None

    def _assign_chain_switches(self, chains):
        for index, switch in enumerate(self.chain_switches):
            if index < len(chains):
                switch_action = lambda chain=chains[index]: self._select_chain(chain)
            else:
                switch_action = None
        self._chain_switch_actions[index] = switch_action

    def _select_chain(self, chain):
        macro = self._chain_selector_macro
        if macro is None or not liveobj_valid(chain):
            return
        chain_index = list(self._rack_device.chains).index(chain)
        chain_count = len(self._rack_device.chains)
        macro.value = (chain_index + 0.5) * (127.0 / chain_count)

    def _current_chain_index(self):
        macro = self._chain_selector_macro
        if macro is None or not liveobj_valid(self._rack_device):
            return None
        chain_count = len(self._rack_device.chains)
        if chain_count == 0:
            return None
        band = 127.0 / chain_count
        index = int(macro.value // band)
        return max(0, min(index, chain_count - 1))

    def _update_chain_switches(self, *_):
        for index, control in enumerate(self.chain_switches):
            element = control._control_element
            if element is None:
                continue

            if index < len(self._focused_chains):
                chain = self._focused_chains[index]
                element.set_display_name(chain.name)
                element.set_background_color(chain.color_index)
                element._do_send_value(127 if index == self._current_chain_index() else 0)
            else:
                element.set_display_name("")
                element.set_background_color(70)
                element._do_send_value(0)

    def _toggle_copy_paste(self):
        if self._copied_clip_slot is None:
            if liveobj_valid(self._focused_clip_slot) and self._focused_clip_slot.has_clip:
                self._copied_clip_slot = self._focused_clip_slot
        else:
            if liveobj_valid(self._focused_clip_slot) and self._can_paste_into(self._focused_clip_slot):
                self._copied_clip_slot.duplicate_clip_to(self._focused_clip_slot)
            self._copied_clip_slot = None

    def _can_paste_into(self, destination_slot):
        source_clip = self._copied_clip_slot.clip
        if not liveobj_valid(source_clip):
            return False
        destination_track = destination_slot.canonical_parent
        return source_clip.is_audio_clip == destination_track.has_audio_input

    def delete_focused_clip(self):
        if liveobj_valid(self._focused_clip_slot):
            action.delete(self._focused_clip_slot)

    def set_static_labels_deferred(self):
        self._tasks.add(task.sequence(task.wait(0), task.run(self.set_static_labels)))

    def set_static_labels(self):
        for control, label in ((self.stop_button, "\\s"),(self.record_button, "\\c") , (self.exit_focus_button, "\\K")):
            element = control._control_element
            if element is not None:
                element.set_display_name(label)
                self._update_chain_switches()
