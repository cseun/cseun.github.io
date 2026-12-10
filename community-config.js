// 공개 API 주소입니다. 비밀번호는 Cloudflare 서버 secret으로만 설정합니다.
window.PORTFOLIO_API_URL = ['localhost', '127.0.0.1'].includes(location.hostname)
  ? location.origin
  : "https://portfolio-community.cseeun98.workers.dev";
