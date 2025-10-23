from testcases import *


@用例名称("test_发布内部工艺订单")
@用例描述("""
1. 登录系统, 对工艺进行配置
2. 进入工艺管理-发布内部工艺订单
创建人: 刘雪艳
""")
@用例级别(普通)
def test_发布内部工艺订单(new_context):
    with 测试步骤("登录系统, 对工艺进行配置"):
        my_page_中模网, 用户名, 密码 = PageIns.使用new_context登录并返回实例化的page(new_context, "中模网")
        # my_page_中模网.账户管理_部门管理.工艺流程设置_接收_上机_移交方案(用户名="aaaa", 密码="123789", 部门="技术部")
        # my_page_中模网.工艺管理_流程设置.工艺管理_验收流程()
    #     my_page_中模网.工艺管理_工艺信息管理.配置加工方(工艺编号="3", 加工部门="技术部")
    #     my_page_中模网.工艺管理_工艺信息管理.配置加工方(工艺编号="7", 加工部门="技术部")
    with 测试步骤("进入工艺管理-发布订单"):
        工艺流程信息 = dict(设置工艺流程1="2", 设置工艺流程2="3", 设置工艺流程3="4")
        工艺订单单号 = my_page_中模网.工艺管理_发布订单.发布订单(明细数量=1, 工艺流程=工艺流程信息)
        my_page_Chloe = PageIns.使用new_context登录并返回实例化的page(new_context, "Chloe")[0]
        for i in range(len(工艺流程信息)):
            my_page_Chloe.工艺管理_新增接收.搜索接收(工艺订单单号)
            my_page_Chloe.page.wait_for_timeout(2_000)
            my_page_Chloe.工艺管理_新增上机.搜索上机(工艺订单单号)
            my_page_Chloe.工艺管理_新增移交.搜索移交(工艺订单单号)
        my_page_Chloe.page.close()
        my_page_中模网.工艺管理_新增验收.搜索验收(工艺订单单号)
        my_page_中模网.工艺管理_订单列表.已完成明细详情(工艺订单单号)
        my_page_中模网.page.close()



