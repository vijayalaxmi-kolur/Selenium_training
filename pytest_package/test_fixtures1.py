import pytest



# @pytest.fixture(autouse=True)
# def greet():
#     print('good morning')
#     yield
#     print('good evening')
# class TestSample:
#
#     def test_login(self):
#         print('logged in')
#
#     def test_logout(self):
#         print('logged out')
#

# test_fixtures1.py::TestSample::test_login good morning
# logged in
# PASSEDgood evening
#
# test_fixtures1.py::TestSample::test_logout good morning
# logged out
# PASSEDgood evening

#-----------------------------------------------------------------------------------------------------------------------------

# @pytest.fixture(autouse=True,scope='class')
#
# def greet():
#     print('good morning')
#     yield
#     print('good evening')
#
# class TestLogin:
#     def test_log_in(self):
#         print('logged in')
#
#     def test_logout(self):
#         print('logged out')
#
# class TestDisplay:
#     def test_chrome(self):
#         print('chrome executing')
#
#     def test_edge(self):
#         print('edge executing')

# test_fixtures1.py::TestLogin::test_log_in good morning
# logged in
# PASSED
# test_fixtures1.py::TestLogin::test_logout logged out
# PASSEDgood evening
#
# test_fixtures1.py::TestDisplay::test_chrome good morning
# chrome executing
# PASSED
# test_fixtures1.py::TestDisplay::test_edge edge executing
# PASSEDgood evening


#----------------------------------------------------------------------------------------------------------------------------
# @pytest.fixture(scope='class')
#
# def greet():
#     print('good morning')
#     yield
#     print('good evening')
#
# class TestLogin:
#     def test_log_in(self):
#         print('logged in')
#
#     def test_logout(self):
#         print('logged out')
#
# class TestDisplay:
#     def test_chrome(self,greet):
#         print('chrome executing')
#
#     def test_edge(self,greet):
#         print('edge executing')

# test_fixtures1.py::TestLogin::test_log_in logged in
# PASSED
# test_fixtures1.py::TestLogin::test_logout logged out
# PASSED
# test_fixtures1.py::TestDisplay::test_chrome good morning
# chrome executing
# PASSED
# test_fixtures1.py::TestDisplay::test_edge edge executing
# PASSEDgood evening

#----------------------------------------------------------------------------------------------------------------------------

# @pytest.fixture(autouse=True, scope='session')
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# class TestDisplay:
#
#     def test_gmail(self):
#         print("gmail executing")
#
#     def test_outlook(self):
#         print("outlook executing")
#
#     def test_yahoo(self):
#         print("yahoo executing")
#

# test_fixtures1.py::TestSample::test_login Good morning
# login executing
# PASSED
# test_fixtures1.py::TestSample::test_signup signup executing
# PASSED
# test_fixtures1.py::TestSample::test_logout logout executing
# PASSED
# test_fixtures1.py::TestDisplay::test_gmail gmail executing
# PASSED
# test_fixtures1.py::TestDisplay::test_outlook outlook executing
# PASSED
# test_fixtures1.py::TestDisplay::test_yahoo yahoo executing
# PASSEDGood evening

#-----------------------------------------------------------------------------------------------------------------------------

