#include <linux/module.h>    // included for all kernel modules
#include <linux/kernel.h>    // included for KERN_INFO
#include <linux/init.h>      // included for __init and __exit macros

MODULE_LICENSE("GPL");
MODULE_AUTHOR("<your full name>");
MODULE_DESCRIPTION("<a description of what the module does>");

static int my_module_init(void)
{
    printk(KERN_INFO "Hello <your name>, your student number is <your student number>!\n");
    return 0;    // Non-zero return means that the module couldn't be loaded.
}

static void my_module_exit(void)
{
    printk(KERN_INFO "Goodbye <your_name>.\n");
}

module_init(my_module_init);
module_exit(my_module_exit);