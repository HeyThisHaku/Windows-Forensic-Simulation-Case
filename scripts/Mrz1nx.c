#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <windows.h>

static void ensure_dir(const char *path) {
    CreateDirectoryA(path, NULL);
}

static void print_banner(void) {
    printf("============================================================\n");
    printf("   MrZ1nx Underground Ticket Desk v2.4 [Encrypted Relay]    \n");
    printf("   Vendor Bypass: GA / JT / QG / ID / QZ / KAI / VOUCHERS   \n");
    printf("   Operator Alias: MrZ1nx  |  Storefront: @MrZ1nx_Deals     \n");
    printf("============================================================\n");
}

static void touch_and_read_log(const char *filepath) {
    FILE *fp = fopen(filepath, "r");
    if (fp) {
        char buf[256];
        while (fgets(buf, sizeof(buf), fp) != NULL) {
            /* read into memory to simulate active chat session */
        }
        fclose(fp);
    }
}

static void run_auto_session(const char *tmp_dir) {
    char log_root[MAX_PATH];
    char chat_dir[MAX_PATH];
    char client_dir[MAX_PATH];
    char path_buf[MAX_PATH];

    snprintf(log_root, sizeof(log_root), "%s\\log", tmp_dir);
    snprintf(chat_dir, sizeof(chat_dir), "%s\\log\\chat", tmp_dir);
    snprintf(client_dir, sizeof(client_dir), "%s\\log\\client", tmp_dir);

    ensure_dir(log_root);
    ensure_dir(chat_dir);
    ensure_dir(client_dir);

    const char *chat_files[] = {
        "chat_20261104_marcus_vance.txt",
        "chat_20261107_elena_rostova.txt",
        "chat_20261110_daniel_tan.txt",
        "chat_20261112_sophia_hartono.txt",
        "chat_20261115_rizky_pratama.txt",
        "chat_20261118_amanda_chen.txt",
        "chat_20261121_hendra_wijaya.txt",
        "chat_20261124_kevin_alverio.txt",
        "chat_20261126_nadia_kusuma.txt",
        "chat_20261128_marcus_vip_pass.txt"
    };

    for (int i = 0; i < 10; i++) {
        snprintf(path_buf, sizeof(path_buf), "%s\\%s", chat_dir, chat_files[i]);
        touch_and_read_log(path_buf);
    }

    snprintf(path_buf, sizeof(path_buf), "%s\\clients_vip_list.csv", client_dir);
    touch_and_read_log(path_buf);

    snprintf(path_buf, sizeof(path_buf), "%s\\client_orders_nov2026.csv", client_dir);
    touch_and_read_log(path_buf);

    printf("[*] Loaded 10 active buyer threads from %%TMP%%\\log\\chat\\\n");
    printf("[*] Loaded VIP client ledger from %%TMP%%\\log\\client\\\n");
    printf("[*] Relay node synced. Waiting for operator command...\n");
    Sleep(1500);
}

int main(int argc, char *argv[]) {
    char tmp_dir[MAX_PATH];
    DWORD len = GetEnvironmentVariableA("TMP", tmp_dir, MAX_PATH);
    if (len == 0 || len >= MAX_PATH) {
        strcpy(tmp_dir, "C:\\Windows\\Temp");
    }

    print_banner();

    if (argc > 1 && strcmp(argv[1], "--sync") == 0) {
        run_auto_session(tmp_dir);
        return 0;
    }

    char cmd[256];
    printf("Type 'sync', 'clients', 'chats', or 'exit':\n");
    while (1) {
        printf("MrZ1nx> ");
        if (!fgets(cmd, sizeof(cmd), stdin)) break;
        cmd[strcspn(cmd, "\r\n")] = 0;
        if (strcmp(cmd, "exit") == 0 || strcmp(cmd, "quit") == 0) {
            break;
        } else if (strcmp(cmd, "sync") == 0) {
            run_auto_session(tmp_dir);
        } else if (strcmp(cmd, "clients") == 0) {
            printf("[Client DB] %s\\log\\client\\clients_vip_list.csv\n", tmp_dir);
        } else if (strcmp(cmd, "chats") == 0) {
            printf("[Chat Logs] %s\\log\\chat\\\n", tmp_dir);
        } else {
            printf("Unknown command: %s\n", cmd);
        }
    }
    return 0;
}
