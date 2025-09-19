from testcases import *


@用例名称("test_发布内部工艺订单")
@用例描述("""
1. 登录系统
2. 进入工艺管理-发布内部工艺订单
创建人: 刘雪艳
""")
@用例级别(普通)
def test_工艺加工方设置(new_context):
    my_page_中模网 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")[0]
    my_page_中模网.工艺管理_工艺信息管理.配置加工方("3", "外协测试A")

