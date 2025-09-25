import pytest
def multiply(a,b):
    return  a*b

@pytest.fixture
def test_fixture():
    print("---set up the for testing")
    yield  {"data": "Testing is being done"}    # here control goes to test cases
    print("closing the testing env")


# class Test_py():
#
#     def setup_method(self):
#         print("---setting up env. for testing")
#
#     def teardown_method(self):
#         print("---cleaning up the env. after testing")
#
#     def test_multiple(self):
#         assert multiply(3,5) == 15
#
#     def test_neg_multiple(self):
#         assert multiply(3,-5) == -15




class Test_py_with_decorator():
    def test_multiple(self ,test_fixture):
        print(test_fixture["data"])
        assert multiply(3,5) == 15

    def test_neg_multiple(self , test_fixture):
        print(test_fixture["data"])

        assert multiply(3,-5) == -15