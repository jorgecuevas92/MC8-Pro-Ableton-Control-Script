from ableton.v3.control_surface.components import SessionNavigationComponent as SessionNavigationComponentBase

import logging
log = logging.getLogger(__name__)

class SessionNavigationComponent(SessionNavigationComponentBase):
    def set_page_up_button(self, button):
        super().set_page_up_button(button)
        if button is not None:
            button.set_display_name("\\u")
            button.set_background_color(69)

    def set_page_down_button(self, button):
        super().set_page_down_button(button)
        if button is not None:
            button.set_display_name("\\d")
            button.set_background_color(69)