
# LZU DSLAB CHANGE

'''
LZU DSLAB CHANGE
Add this .py file to adapt to the RAMpage based 
on memtester which is a open source tool using 
to test for faulty memory subsystem.
It is implemented on EulixOS for RISC-V64.
'''
from tester.scanner_baseclass import ScannerBaseclass
import subprocess
import time  # 引入时间模块，用于在日志中打时间戳

MEMTESTER_LOG_PATH = "/root/rampage/userspace/memtester_execution_details.log"

class MemtesterWrapper(ScannerBaseclass):
    @staticmethod
    def name():
        return "memtester (external tool)"

    @staticmethod
    def shortname():
        return "memtester"

    def __init__(self, reporting, extra_args=""):
        super().__init__(reporting)

        if isinstance(extra_args, str):
            self.extra_args = extra_args.split()
        else:
            self.extra_args = extra_args

    def test(self, region, offset, length, physaddr):

        size_mb = max(length // (1024 * 1024), 1)
        loops = 1

        cmd = ["/usr/local/bin/memtester"]

        cmd += self.extra_args

        cmd.append(f"{size_mb}M")
        cmd.append(str(loops))          

        try:

            with open(MEMTESTER_LOG_PATH, "a") as log_file:

                header = f"\n{'='*20} Run at {time.strftime('%Y-%m-%d %H:%M:%S')} {'='*20}\n"
                header += f"Command: {' '.join(cmd)}\n"
                log_file.write(header)
                log_file.flush() # 确保头信息先写入硬盘

                subprocess.run(cmd,
                               stdout=log_file,
                               stderr=subprocess.STDOUT,
                               check=True)

        except subprocess.CalledProcessError:

            return [offset]

        return []

ScannerBaseclass.register(MemtesterWrapper)
