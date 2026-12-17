CREATE OR REPLACE VIEW corporate_analytics.v_tcs_kpi_summary AS
SELECT 
    Quarter,
    Fiscal_Year,
    Revenue_Cr,
    LAG(Revenue_Cr) OVER (ORDER BY Fiscal_Year, Quarter) AS Prev_Quarter_Rev_Cr,
    ROUND(
        ((Revenue_Cr - LAG(Revenue_Cr) OVER (ORDER BY Fiscal_Year, Quarter))
        / LAG(Revenue_Cr) OVER (ORDER BY Fiscal_Year, Quarter)) * 100,
    2) AS QoQ_Rev_Growth_Pct,
    Operating_Profit_Cr,
    ROUND((Operating_Profit_Cr / Revenue_Cr) * 100, 2) AS Operating_Margin_Pct,
    Net_Income_Cr,
    ROUND((Net_Income_Cr / Revenue_Cr) * 100, 2) AS Net_Profit_Margin_Pct,
    Total_Headcount,
    Total_Headcount - LAG(Total_Headcount) OVER (ORDER BY Fiscal_Year, Quarter) AS Net_Headcount_Change,
    ROUND((Revenue_Cr * 100) / Total_Headcount, 2) AS Rev_Per_Employee_Lakhs,
    Attrition_Rate_Pct,
    Utilization_Rate_Pct
FROM corporate_analytics.tcs_performance
ORDER BY Fiscal_Year, Quarter;