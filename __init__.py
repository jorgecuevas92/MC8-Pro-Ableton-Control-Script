from ableton.v3.control_surface import ControlSurface
from ableton.v3.base import const

from .specification import MC8ProControlSurfaceSpec
from .components.slot_focus import SlotFocusComponent
from .modes import create_matrix_modes

from .SysExMessenger import SysExMessenger

import logging
log = logging.getLogger(__name__)

from ableton.v2.control_surface import capabilities as caps

class MC8ProControlSurface(ControlSurface):
    def __init__(self, c_instance=None, *a, **k):
        super().__init__(specification=MC8ProControlSurfaceSpec, c_instance=c_instance, *a, **k)

    def setup(self):
        super().setup()

        sysex_messenger = SysExMessenger(send_midi_callback=self._send_midi)

        session = self.component_map["Session"]
        session_navigation = self.component_map["Session_Navigation"]
        slot_focus = self.component_map["Slot_Focus"]

        slot_focus.set_session_ring(session._session_ring)

        matrix_modes = create_matrix_modes(self, session, session_navigation, slot_focus)

        self.component_map["Matrix_Modes"] = matrix_modes
        slot_focus.set_matrix_modes(matrix_modes)
        sysex_messenger.set_matrix_modes(matrix_modes)

        self.elements.set_sysex_messenger(sysex_messenger)
        slot_focus.set_sysex_messenger(sysex_messenger)

        matrix_modes.set_enabled(True)

        if hasattr(session, "_session_ring"):
            session._session_ring.set_enabled(True)

    def _get_additional_dependencies(self):
        slot_focus = SlotFocusComponent(name="Slot_Focus")
        self.component_map["Slot_Focus"] = slot_focus

        return {
            "slot_focus": const(slot_focus)
            }

    def send_morningstar_midi(self, status, target_cc, preset_id):

        midi_tuple = (status, target_cc, preset_id)
        # logger.info("Morningstar Custom Routing: Status={}, CC={}, Val={}".format(status, target_cc, preset_id))

        # Check if Ableton is accumulating MIDI optimization buffers
        if self._accumulate_midi_messages:
            entry = (self._midi_message_count, midi_tuple)
            
            # Use a unique tuple descriptor to avoid overwriting or clashing with 
            # standard CC values in the global cache dictionary
            self._midi_message_dict[('morningstar', preset_id)] = entry
            self._midi_message_count += 1
        else:
            # Safely pass it down to Ableton's raw output port pipeline
            self._do_send_midi(midi_tuple)
        return True

def get_capabilities():
    return {
        caps.CONTROLLER_ID_KEY: caps.controller_id(vendor_id=0, product_ids=[0], model_name="MC8 Pro"),
        caps.PORTS_KEY: [
            caps.inport(props=[caps.NOTES_CC, caps.SCRIPT]),
            caps.outport(props=[caps.NOTES_CC, caps.SCRIPT]) # <-- caps.SCRIPT is what unlocks the GUI Ring!
        ]
    }


def create_instance(c_instance):
    """
    Instantiates the custom control surface script.
    """
    return MC8ProControlSurface(c_instance)
