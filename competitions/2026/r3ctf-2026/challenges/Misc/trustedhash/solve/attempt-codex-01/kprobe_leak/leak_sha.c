#include <linux/module.h>
#include <linux/kernel.h>
#include <linux/kprobes.h>
#include <linux/uaccess.h>
#include <linux/string.h>
#include <linux/ptrace.h>

MODULE_LICENSE("GPL");
MODULE_AUTHOR("codex");
MODULE_DESCRIPTION("trustedhash plaintext detector");

static struct kprobe kp;
static int leaked;

static int pre_handler(struct kprobe *p, struct pt_regs *regs)
{
    const unsigned char *data = (const unsigned char *)regs->si;
    unsigned int len = (unsigned int)regs->dx;
    char buf[160];
    unsigned int n;

    if (leaked || len < 7 || len >= sizeof(buf))
        return 0;
    memset(buf, 0, sizeof(buf));
    n = len < sizeof(buf) - 1 ? len : sizeof(buf) - 1;
    if (copy_from_kernel_nofault(buf, data, n) != 0)
        return 0;
    if (!memcmp(buf, "R3CTF{", 6)) {
        leaked = 1;
        pr_alert("TRUSTEDHASH_LEAK:%s\n", buf);
    }
    return 0;
}

static int __init leak_init(void)
{
    int ret;
    kp.symbol_name = "__sha256_update";
    kp.pre_handler = pre_handler;
    ret = register_kprobe(&kp);
    pr_info("trustedhash leak module loaded ret=%d\n", ret);
    return ret;
}

static void __exit leak_exit(void)
{
    unregister_kprobe(&kp);
    pr_info("trustedhash leak module unloaded\n");
}

module_init(leak_init);
module_exit(leak_exit);
