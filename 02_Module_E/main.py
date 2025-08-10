import os
import pytest

if __name__ == '__main__':
    pytest.main(["-sq","./test","--clean-alluredir","--alluredir=./allure/tmp"])
    os.system("allure generate ./allure/tmp -o ./allure/report -c")