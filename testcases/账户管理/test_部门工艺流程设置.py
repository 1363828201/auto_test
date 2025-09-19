from testcases import *


def test_工艺流程设置(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.账户管理_部门管理.工艺流程设置_接收方案使用二维码流转()

