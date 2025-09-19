class MyData:
    def __init__(self, local=True, excel=None, yaml=None):
        self.local = local
        self.excel = excel
        self.yaml = yaml

    def userinfo(self, 被测环境, 角色名称):
        user = ""
        if self.excel:
            pass
            # todo 把Excel转换成字典的方法
        elif self.yaml:
            pass
            # todo 把yaml转换成字典的方法
        else:
            user = {"tzmcloud":
                        {"中模网":
                             {"username": "aaaa", "password": "123456"},
                         "Chloe":
                             {"username": "Chloe", "password": "123456"},
                         "外协测试A":
                             {"username": "外协测试A", "password": "123456"},
                         "外协测试B":
                             {"username": "外协测试B", "password": "123456"}
                         },
                    "nzm":
                        {"中模网":
                             {"username": "aaaa", "password": "123789"},
                         "Chloe":
                             {"username": "Chloe", "password": "123456"},
                         "外协测试A":
                             {"username": "外协测试A", "password": "123456"},
                         "外协测试B":
                             {"username": "外协测试B", "password": "123456"}
                         },
                    "test.erp":
                        {"中模网":
                             {"username": "aaaa", "password": "123456"},
                         "Chloe":
                             {"username": "Chloe", "password": "123456"},
                         "外协测试A":
                             {"username": "外协测试A", "password": "123456"},
                         "外协测试B":
                             {"username": "外协测试B", "password": "123456"}
                         },
                    "erp":
                        {"中模网":
                             {"username": "aaaa", "password": "123789"},
                         "Chloe":
                             {"username": "Chloe", "password": "123456"},
                         "外协测试A":
                             {"username": "外协测试A", "password": "123456"},
                         "外协测试B":
                             {"username": "外协测试B", "password": "123456"}
                         },
                    "192.168.5.72":
                        {"中模网":
                             {"username": "aaaa", "password": "123789"},
                         "Chloe":
                             {"username": "Chloe", "password": "123456"},
                         "外协测试A":
                             {"username": "外协测试A", "password": "123456"},
                         "外协测试B":
                             {"username": "外协测试B", "password": "123456"}
                         },
                    "192.168.5.170":
                        {"中模网":
                             {"username": "aaaa", "password": "123456"},
                         "Chloe":
                             {"username": "Chloe", "password": "123456"},
                         "外协测试A":
                             {"username": "外协测试A", "password": "123456"},
                         "外协测试B":
                             {"username": "外协测试B", "password": "123456"}
                         },
                    "192.168.5.179":
                        {"中模网":
                             {"username": "aaaa", "password": "123456"},
                         "Chloe":
                             {"username": "Chloe", "password": "123456"},
                         "外协测试A":
                             {"username": "外协测试A", "password": "123456"},
                         "外协测试B":
                             {"username": "外协测试B", "password": "123456"}
                         },
                    }

        return user[被测环境][角色名称]
