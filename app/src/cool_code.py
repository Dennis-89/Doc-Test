from attrs import define, field


@define(frozen=True)
class Box:
    """
    Represent a Box. A Box is a super magic thing, even I don't know what it is.

    :type content: int
    :param content: The number you want to put into the box.
    """

    content = field()

    def get_box_output(self, some_magic):
        """
        Depending on the box content and the given magic, the output will be generated.

        :type some_magic: float
        :param some_magic: The super special extra
        :return: The box output as float
        """
        return self.content * some_magic
