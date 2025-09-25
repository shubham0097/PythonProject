import unittest

def add(a,b):
    return a + b

def subtraction(a,b):
    return a-b

#------------------------DEFINING TEST CASES-----------------------
class TestAddition(unittest.TestCase):
    def setUp(self):
        print( "SETTING UP THE ENV.")

    def tearDown(self):
        print( "Cleaning up the Env.")

    def test_addition(self):
        self.assertEqual(add(2,3) , 5)


class TestSubtraction(unittest.TestCase):
    def setUp(self):
        print("SETTING UP THE ENV.")

    def tearDown(self):
        print("Cleaning up the Env.")
    def test_subtraction(self):
        self.assertTrue(subtraction(8,3) == 4)



#------------------------DEFINING TEST SUITE-----------------------

def suite():
    suite = unittest.TestSuite
    suite.addTest(unittest.makeSuite(TestAddition))
    suite.addTest(unittest.makeSuite(TestSubtraction))
    return suite
#------------------------DEFINING TEST RUNNER-----------------------

if __name__ == "__main__":

    #You want to run only a specific set of tests   or Full control over what’s run and how it’s run

    runner = unittest.TextTestRunner()
    runner.run(suite)

    #  below code runs automatically all test cases
    # unittest.main()
