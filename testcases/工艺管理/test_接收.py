from testcases import *


@用例名称("test_接收")
@用例描述("""
1. 登录系统
2. 进入工艺管理-新增接收页面,选择明细接收
创建人: 刘雪艳
""")
@用例级别(普通)
def test_接收(new_context):
    with 测试步骤("登录系统"):
        my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "Chloe")[0]
    with 测试步骤("进入工艺管理-新增接收页面,选择明细接收"):
        my_page_中模网.工艺管理_新增接收.搜索接收()



