from models.report import Report

class ReportGenerator:
    def generate_sales_report(self, start_date, end_date):
        return Report.query.filter(Report.date >= start_date, Report.date <= end_date).all()