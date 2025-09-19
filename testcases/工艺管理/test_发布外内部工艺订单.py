from testcases import *


@用例名称("test_发布外内部工艺订单")
@用例描述("""
1. 登录系统, 对工艺进行配置
2. 进入工艺管理-发布外内部工艺订单
创建人: 刘雪艳
""")
@用例级别(普通)
def test_发布外内部工艺订单(new_context):
    with 测试步骤("登录系统, 对工艺进行配置"):
        my_page_中模网, 用户名, 密码 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")
        my_page_中模网.账户管理_部门管理.工艺流程设置_接收_上机_移交方案(用户名=用户名, 密码=密码, 部门="技术部")
        my_page_中模网.工艺管理_流程设置.工艺管理_验收流程()
        my_page_中模网.工艺管理_工艺信息管理.配置加工方(工艺编号="3", 加工部门="外协测试A")
        my_page_中模网.工艺管理_工艺信息管理.配置加工方(工艺编号="7", 加工部门="技术部")
        my_page_中模网.外协中心_设置指派流程.自动指派()
        my_page_中模网.外协中心_设置外协流程.接收出货收货()
    with 测试步骤("进入工艺管理-发布订单"):
        工艺流程信息 = dict(设置工艺流程1="3外", 设置工艺流程2="7")
        外协加工方 = dict(外协加工方1="外协测试A")
        工艺订单单号 = my_page_中模网.工艺管理_发布订单.发布订单(明细数量=1, 工艺流程=工艺流程信息, 外协加工方=外协加工方)
        my_page_外协测试A, 用户名, 密码 = PageIns.使用new_context登录并返回实例化的page(new_context, "外协测试A")
        my_page_外协测试A.机加工销售中心_全部订单.接收(工艺订单单号)
        my_page_外协测试A.机加工销售中心_出货订单.出货(工艺订单单号)
        my_page_外协测试A.page.close()
        my_page_Chloe = PageIns.使用new_context登录并返回实例化的page(new_context, "Chloe")
        my_page_Chloe.外协中心_订单收货.收货(工艺订单单号)
        my_page_Chloe.工艺管理_新增接收.接收(工艺订单单号)
        my_page_Chloe.工艺管理_新增上机.上机(工艺订单单号)
        my_page_Chloe.工艺管理_新增移交.移交(工艺订单单号)
        my_page_Chloe.page.close()
        my_page_中模网.工艺管理_新增验收.验收(工艺订单单号)
        my_page_中模网.工艺管理_订单列表.已完成明细详情(工艺订单单号)
        my_page_中模网.page.close()



