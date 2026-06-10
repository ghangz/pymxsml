import unittest

from pymxsml import mxsml_extension


class ExtensionErrorSubclassTest(unittest.TestCase):
    def test_generates_named_error_subclass(self):
        error = mxsml_extension.MXSMLEXError(mxsml_extension.MXSMLEX_ERROR_TIMEOUT)

        self.assertEqual(type(error).__name__, "MXSMLEXError_Timeout")
        self.assertIs(type(error), mxsml_extension.MXSMLEXError_Timeout)


if __name__ == "__main__":
    unittest.main()
