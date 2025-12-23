import unittest
from src.lua_converter import convert_to_lua_table

class TestLuaConverter(unittest.TestCase):
    def test_convert_to_lua_table(self):
        data = [
            ["Model Engine", "Name", "Architecture", "Liter", "Weight", "Sustainability", "Low Torque", "Intermediate Couple", "Higt Torque", "Rev Limiter", "Turbo", "Turbo Pressure", "Max Regime", "Motor Inertia Ratio"],
            ["stock", "B1A6", "I4", "2.0", "140", "1", "126", "140", "136", "6500", "no", "0", "7000", "1"],
            ["RS20", "RS20", "I4", "2.0", "190", "1", "171", "176", "160", "7200", "no", "0", "7400", "1"]
        ]
        expected = 'return {\n    {\n        model_engine = "stock",\n        name = "B1A6",\n        architecture = "I4",\n        liter = "2.0",\n        weight = "140",\n        sustainability = "1",\n        low_torque = "126",\n        intermediate_couple = "140",\n        higt_torque = "136",\n        rev_limiter = "6500",\n        turbo = "no",\n        turbo_pressure = "0",\n        max_regime = "7000",\n        motor_inertia_ratio = "1"\n    },\n    {\n        model_engine = "RS20",\n        name = "RS20",\n        architecture = "I4",\n        liter = "2.0",\n        weight = "190",\n        sustainability = "1",\n        low_torque = "171",\n        intermediate_couple = "176",\n        higt_torque = "160",\n        rev_limiter = "7200",\n        turbo = "no",\n        turbo_pressure = "0",\n        max_regime = "7400",\n        motor_inertia_ratio = "1"\n    },\n}'
        self.assertEqual(convert_to_lua_table(data), expected)

if __name__ == '__main__':
    unittest.main()
