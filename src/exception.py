class LogLensError(Exception):
    '''项目所有异常基类'''
    pass

class LogFileNotFoundError(LogLensError):
    def __init__(self):
        super().__init__(f'日志文件不存在')
    
class LogParseError(LogLensError):
    '''解析失败类'''
    def __init__(self, line_no, line):
        self.line_no = line_no
        super().__init__(f"第{line_no}行无法解析：{line[:50]}")

class ConfigError(LogLensError):
    pass
