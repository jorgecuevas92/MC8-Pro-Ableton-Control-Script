from ableton.v3.base import  depends, inject, const
from ableton.v3.control_surface.components import SessionComponent as SessionComponentBase
from .session_clip_slot import SessionClipSlotComponent

class SessionComponent(SessionComponentBase):
    @depends(slot_focus=const(None))
    def __init__(self, *a, slot_focus=None, **k):
        k["clip_slot_component_type"] = k.get("clip_slot_component_type") or SessionClipSlotComponent
        with inject(slot_focus=const(slot_focus)).everywhere():
            super().__init__(*a, **k)

