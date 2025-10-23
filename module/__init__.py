import pytest
import time
import datetime
import os
import sys
import re
import random
from playwright.sync_api import Page, expect, BrowserContext, Locator, sync_playwright
from module.BasePage import PageObject
from utils.GetPath import get_path
from filelock import FileLock
from data_module.auth_data import MyData
from utils.globalMap import GlobalMap
from module.登录页 import 登录页_类
from module.首页 import 外协测试A_首页_类, 中模网_首页_类, 外协测试B_首页_类, Chloe_首页_类
from module.工艺管理_发布订单 import 工艺管理_发布订单_类
from module.工艺管理_发布订单_新 import 工艺管理_发布订单_新_类
from module.外协中心_设置指派流程 import 外协中心_设置指派流程_类
from module.外协中心_设置审批流程 import 外协中心_设置审批流程_类
from module.采购管理_采购计划 import 采购管理_采购计划_类
from module.采购管理_采购审批记录 import 采购管理_采购审批记录_类
from module.采购管理_订单列表 import 采购管理_订单列表_类
from module.采购管理_新增订单 import 采购管理_新增订单_类
from module.采购管理_设置采购审批流程 import 采购管理_设置采购审批流程_类
from module.销售管理_订单列表 import 销售管理_订单列表_类
from module.销售管理_设置接收流程 import 销售管理_设置接收流程_类
from module.销售管理_设置发货流程 import 销售管理_设置发货流程_类
from module.销售管理_待发货列表 import 销售管理_待发货列表_类
from module.采购管理_收货列表 import 采购管理_收货列表_类
from module.机加工销售中心_全部订单 import 机加工销售中心_全部订单_类
from module.机加工销售中心_出货订单 import 机加工销售中心_出货订单_类
from module.外协中心_订单收货 import 外协中心_订单收货_类
from module.工艺管理_新增接收 import 工艺管理_新增接收_类
from module.工艺管理_新增上机 import 工艺管理_新增上机_类
from module.工艺管理_新增移交 import 工艺管理_新增移交_类
from module.工艺管理_新增验收 import 工艺管理_新增验收_类
from module.工艺管理_订单列表 import 工艺管理_订单列表_类
from module.工艺管理_流程设置 import 工艺管理_流程设置_类
from module.工艺管理_工艺品质检验 import 工艺管理_工艺品质检验_类
from module.采购管理_设置订单流程 import 采购管理_设置订单流程_类
from module.采购管理_待品检 import 采购管理_待品检_类
from module.外协中心_品检列表 import 外协中心_品检列表_类
from module.采购管理_品检记录 import 采购管理_品检记录_类
from module.销售管理_需方退货单 import 销售管理_需方退货单_类
from module.采购管理_待入库列表 import 采购管理_待入库列表_类
from module.外协中心_订单指派 import  外协中心_订单指派_类
from module.销售管理_设置转工艺流程 import 销售管理_设置转工艺流程_类
from module.销售管理_内部订单列表 import 销售管理_内部订单列表_类
from module.工艺管理_工艺信息管理 import 工艺管理_工艺信息管理_类
from module.采购管理_新增退货单 import 采购管理_新增退货单_类
from module.外协中心_设置外协流程 import 外协中心_设置外协流程_类
from module.账户管理_部门管理 import 账户管理_部门管理_类
from module.销售管理_手工订单列表 import 销售管理_手工订单列表_类
from module.工艺管理_待转销售单 import 工艺管理_待转销售单_类
from module.工艺管理_出货列表 import 工艺管理_出货列表_类
from module.外协中心_新增订单 import 外协中心_新增订单_类
from module.外协中心_订单验收 import 外协中心_订单验收_类
from module.工艺管理_成本核算 import 工艺管理_成本核算_类


class PageIns:
    def __init__(self, page: Page):
        self.page = page
        self.登录页 = 登录页_类(self.page)
        self.外协测试A_首页 = 外协测试A_首页_类(self.page)
        self.外协测试B_首页 = 外协测试B_首页_类(self.page)
        self.中模网_首页 = 中模网_首页_类(self.page)
        self.Chloe_首页 = Chloe_首页_类(self.page)
        self.工艺管理_发布订单 = 工艺管理_发布订单_类(self.page)
        self.工艺管理_发布订单_新 = 工艺管理_发布订单_新_类(self.page)
        self.外协中心_设置指派流程 = 外协中心_设置指派流程_类(self.page)
        self.外协中心_设置审批流程 = 外协中心_设置审批流程_类(self.page)
        self.采购管理_采购计划 = 采购管理_采购计划_类(self.page)
        self.采购管理_采购审批记录 = 采购管理_采购审批记录_类(self.page)
        self.采购管理_订单列表 = 采购管理_订单列表_类(self.page)
        self.采购管理_新增订单 = 采购管理_新增订单_类(self.page)
        self.采购管理_设置采购审批流程 = 采购管理_设置采购审批流程_类(self.page)
        self.销售管理_订单列表 = 销售管理_订单列表_类(self.page)
        self.销售管理_设置接收流程 = 销售管理_设置接收流程_类(self.page)
        self.销售管理_设置发货流程 = 销售管理_设置发货流程_类(self.page)
        self.销售管理_待发货列表 = 销售管理_待发货列表_类(self.page)
        self.采购管理_收货列表 = 采购管理_收货列表_类(self.page)
        self.机加工销售中心_全部订单 = 机加工销售中心_全部订单_类(self.page)
        self.机加工销售中心_出货订单 = 机加工销售中心_出货订单_类(self.page)
        self.外协中心_订单收货 = 外协中心_订单收货_类(self.page)
        self.工艺管理_新增接收 = 工艺管理_新增接收_类(self.page)
        self.工艺管理_新增上机 = 工艺管理_新增上机_类(self.page)
        self.工艺管理_新增移交 = 工艺管理_新增移交_类(self.page)
        self.工艺管理_新增验收 = 工艺管理_新增验收_类(self.page)
        self.工艺管理_订单列表 = 工艺管理_订单列表_类(self.page)
        self.工艺管理_流程设置 = 工艺管理_流程设置_类(self.page)
        self.工艺管理_工艺品质检验 = 工艺管理_工艺品质检验_类(self.page)
        self.采购管理_设置订单流程 = 采购管理_设置订单流程_类(self.page)
        self.采购管理_待品检 = 采购管理_待品检_类(self.page)
        self.外协中心_品检列表 = 外协中心_品检列表_类(self.page)
        self.采购管理_品检记录 = 采购管理_品检记录_类(self.page)
        self.销售管理_需方退货单 = 销售管理_需方退货单_类(self.page)
        self.采购管理_待入库列表 = 采购管理_待入库列表_类(self.page)
        self.外协中心_订单指派 = 外协中心_订单指派_类(self.page)
        self.销售管理_设置转工艺流程 = 销售管理_设置转工艺流程_类(self.page)
        self.销售管理_内部订单列表 = 销售管理_内部订单列表_类(self.page)
        self.工艺管理_工艺信息管理 = 工艺管理_工艺信息管理_类(self.page)
        self.采购管理_新增退货单 = 采购管理_新增退货单_类(self.page)
        self.外协中心_设置外协流程 = 外协中心_设置外协流程_类(self.page)
        self.账户管理_部门管理 = 账户管理_部门管理_类(self.page)
        self.销售管理_手工订单列表 = 销售管理_手工订单列表_类(self.page)
        self.工艺管理_待转销售单 = 工艺管理_待转销售单_类(self.page)
        self.工艺管理_出货列表 = 工艺管理_出货列表_类(self.page)
        self.外协中心_新增订单 = 外协中心_新增订单_类(self.page)
        self.外协中心_订单验收 = 外协中心_订单验收_类(self.page)
        self.工艺管理_成本核算 = 工艺管理_成本核算_类(self.page)


    @staticmethod
    def 使用new_context登录并返回实例化的page(new_context, 用户别名):
        global_map = GlobalMap()
        被测环境 = global_map.get("env")
        用户名 = MyData().userinfo(被测环境, 用户别名)["username"]
        密码 = MyData().userinfo(被测环境, 用户别名)["password"]
        with FileLock(get_path(f".temp/{被测环境}-{用户别名}.lock")):
            if os.path.exists(get_path(f".temp/{被测环境}-{用户别名}.json")):
                context: BrowserContext = new_context(storage_state=get_path(f".temp/{被测环境}-{用户别名}.json"))
                page = context.new_page()
                my_page = PageIns(page)
                if 用户名 == "外协测试A":
                    my_page.外协测试A_首页.navigate()
                    expect(my_page.外协测试A_首页.undefined.or_(my_page.外协测试A_首页.登录过期).or_(my_page.外协测试A_首页.外协测试A)).to_be_visible()
                    if my_page.中模网_首页.undefined.or_(my_page.中模网_首页.登录过期).count():
                        my_page.登录页.登录(用户名, 密码)
                        my_page.page.context.storage_state(path=get_path(f".temp/{被测环境}-{用户别名}.json"))
                elif 用户名 == "aaaa":
                    my_page.中模网_首页.navigate()
                    expect(my_page.中模网_首页.undefined.or_(my_page.中模网_首页.登录过期).or_(my_page.中模网_首页.中国模具网先生)).to_be_visible()
                    if my_page.中模网_首页.undefined.or_(my_page.中模网_首页.登录过期).count():
                        my_page.登录页.登录(用户名, 密码)
                        my_page.page.context.storage_state(path=get_path(f".temp/{被测环境}-{用户别名}.json"))
                elif 用户名 == "外协测试B":
                    my_page.外协测试B_首页.navigate()
                    expect(my_page.外协测试B_首页.undefined.or_(my_page.外协测试B_首页.登录过期).or_(my_page.外协测试B_首页.外协测试B)).to_be_visible()
                    if my_page.外协测试B_首页.undefined.or_(my_page.外协测试B_首页.登录过期).count():
                        my_page.登录页.登录(用户名, 密码)
                        my_page.page.context.storage_state(path=get_path(f".temp/{被测环境}-{用户别名}.json"))
                elif 用户名 == "Chloe":
                    my_page.Chloe_首页.navigate()
                    expect(my_page.Chloe_首页.undefined.or_(my_page.Chloe_首页.登录过期).or_(my_page.Chloe_首页.Chloe)).to_be_visible()
                    if my_page.Chloe_首页.undefined.or_(my_page.Chloe_首页.登录过期).count():
                        my_page.登录页.登录(用户名, 密码)
                        my_page.page.context.storage_state(path=get_path(f".temp/{被测环境}-{用户别名}.json"))
            else:
                context: BrowserContext = new_context()
                page = context.new_page()
                my_page = PageIns(page)
                my_page.登录页.登录(用户名, 密码)
                my_page.page.context.storage_state(path=get_path(f".temp/{被测环境}-{用户别名}.json"))
        return my_page, 用户名, 密码
