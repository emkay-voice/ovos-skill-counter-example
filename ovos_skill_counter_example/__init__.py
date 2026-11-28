# Counter – made with Emkay Blocks (https://blocks.emkay.ai).
# The blocks are in blocks.json in the repository; open it in Emkay Blocks to change them.
from numbers import Number
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


def _show_text(skill, value):
    """Show a text or a number, big, on the screen."""
    skill.gui.show_text(str(value))


class CounterSkill(OVOSSkill):
    def initialize(self):
        # the skill's variables: there between sentences while the skill runs
        self.count = None

    @intent_handler("count_up.intent")
    def handle_count_up(self, message):
        self.count = (self.count if isinstance(self.count, Number) else 0) + 1
        self.speak_dialog("say_1", {"count": self.count})
        _show_text(self, self.count)

    @intent_handler("reset_the_counter.intent")
    def handle_reset_the_counter(self, message):
        self.count = 0
        self.speak_dialog("say_2")
