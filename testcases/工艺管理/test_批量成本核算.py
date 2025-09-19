from testcases import *


@用例名称("test_验收")
@用例描述("""
1. 登录系统
2. 进入工艺管理-工艺成本
创建人: 刘雪艳
""")
@用例级别(普通)
def test_成本核算(new_context):
    with 测试步骤("登录系统"):
        my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    with 测试步骤("进入工艺管理-工艺成本"):
        my_page_中模网.工艺管理_成本核算.成本核算()



