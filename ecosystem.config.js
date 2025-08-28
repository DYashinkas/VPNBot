module.exports = {
  apps: [
    {
      name: "vpn-telegram-bot",
      script: "venv/bin/python",
      args: "bot/bot.py",
      interpreter: "none",
      cwd: "/opt/vpn-bot",
      env: {
        API_BASE_URL: "http://xui-server:2053",
        XUI_USERNAME: "admin",
        XUI_PASSWORD: "admin",
        BOT_TOKEN: "current",
        SUB_URL_BASE: "https://timeweb.cloud/my/login/2fa-confirm?token=52c19e24-58fd-4b66-88e2-3bcf506c08c1",
        DEFAULT_INBOUND_ID: "3"
      },
      autorestart: true,
      watch: false,
      max_memory_restart: "200M",
      out_file: "/var/log/vpn-bot/out.log",
      error_file: "/var/log/vpn-bot/error.log",
      log_date_format: "YYYY-MM-DD HH:mm Z"
    }
  ]
};