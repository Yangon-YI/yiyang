import pandas as pd
from pathlib import Path
from datetime import datetime


class SalesAIAgent:
    def __init__(self, data_path='sales_data.csv'):
        self.data_path = data_path
        self._ensure_sample_data()
        self.data = pd.read_csv(self.data_path)

    def _ensure_sample_data(self):
        """如果没有销售数据文件，就自动创建一个示例文件"""
        if not Path(self.data_path).exists():
            sample = """date,product,units_sold,revenue
2026-05-01,Widget A,100,5000
2026-05-02,Widget B,80,4000
2026-05-03,Widget A,120,6000
2026-05-04,Widget B,90,4500
2026-05-05,Widget A,130,6500
"""
            Path(self.data_path).write_text(sample, encoding='utf-8')

    def analyze_sales(self):
        """汇总销售数据"""
        summary = self.data.groupby('product').agg({
            'units_sold': 'sum',
            'revenue': 'sum'
        }).reset_index()
        return summary

    def predict_next_day_sales(self):
        """简单预测：用最后一天的数据作为下一天预测"""
        last_day = self.data.iloc[-1]
        return {
            'product': last_day['product'],
            'predicted_units': int(last_day['units_sold']),
            'predicted_revenue': int(last_day['revenue'])
        }

    def generate_report(self):
        """生成销售报告"""
        report_path = 'weekly_report.txt'
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write('销售周报\n')
            f.write(f'生成时间: {datetime.now()}\n\n')
            f.write('历史销售总结:\n')
            f.write(self.analyze_sales().to_string(index=False))
            f.write('\n\n下一天销售预测:\n')
            f.write(str(self.predict_next_day_sales()))

        print(f'报告已生成: {report_path}')


if __name__ == '__main__':
    agent = SalesAIAgent()
    agent.generate_report()