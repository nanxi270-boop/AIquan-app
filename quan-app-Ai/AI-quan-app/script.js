// 更新时间显示
function updateTime() {
    const now = new Date();
    const timeStr = now.toLocaleString('zh-CN', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit'
    });
    document.getElementById('currentTime').textContent = timeStr;
}
// 设置交易类型
function setTradeType(type) {
    const buyBtn = document.querySelector('.btn-buy');
    const sellBtn = document.querySelector('.btn-sell');
    
    if (type === 'buy') {
        buyBtn.classList.add('active');
        sellBtn.classList.remove('active');
    } else {
        sellBtn.classList.add('active');
        buyBtn.classList.remove('active');
    }
}
// 执行交易
function executeTrade() {
    const pair = document.getElementById('tradingPair').value;
    const amount = document.getElementById('amount').value;
    const price = document.getElementById('price').value;
    const type = document.querySelector('.btn-buy.active') ? '买入' : '卖出';
    
    if (!amount || !price) {
        alert('请填写完整的交易信息');
        return;
    }
    
    const total = (amount * price).toFixed(2);
    const message = `确认${type} ${amount} ${pair.split('/')[0]}\n价格: $${price}\n总价: $${total}`;
    
    if (confirm(message)) {
        alert('交易指令已发送！\n（演示模式，实际交易需要连接真实API）');
    }
}
// 初始化
setInterval(updateTime, 1000);
updateTime();
// 模拟价格波动
setInterval(() => {
    const priceInput = document.getElementById('price');
    const currentPrice = parseFloat(priceInput.value);
    const change = (Math.random() - 0.5) * 100;
    const newPrice = (currentPrice + change).toFixed(2);
    priceInput.value = newPrice;
}, 3000);