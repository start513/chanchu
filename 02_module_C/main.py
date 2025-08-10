import os
import pytest
if __name__ == '__main__':
    pytest.main(["-sq","./auto_test_02/test_case/test_goods_add.py","--clean-alluredir","--alluredir=./allure/tmp3"])
    os.system("allure generate ./allure/tmp -o ./allure/report -c")