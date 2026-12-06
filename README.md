# Week 4: Exploratory Data Analysis & Data Storytelling

## Summary of Engagements
This repository contains two analytical deliverables:
1. **County Education Office EDA:** An analysis of 1,200 student records to identify at-risk learners and factors associated with performance, guiding a learner-support budget proposal.
2. **Duka Electronics Board Report:** A one-page visual report and dashboard translating H1 2026 sales data into actionable budget allocation recommendations for the board.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Generate datasets: `python generate_data.py`
3. Run `student_eda.ipynb` from top to bottom to generate EDA figures.
4. Run `board_report.ipynb` from top to bottom to generate the board report and makeover figures.

## 5 Key EDA Insights (County Education)
1. 22% of students are "At Risk" (average score < 60).
2. Study hours and attendance rate are the strongest positive correlates with academic performance.
3. Private school students score 5.8 points higher on average than public school students.
4. This 5.8-point gap persists even when controlling for attendance and study hours, suggesting unmeasured factors (e.g., resources, class size) are at play.
5. Turkana county has the highest concentration of "At Risk" learners (34%), making it a prime target for intervention.

## Board Summary (150 words)
**To:** Duka Electronics Board of Directors  
**Subject:** H1 2026 Sales Performance & H2 Budget Recommendation  

H1 2026 revenue was heavily anchored by the Nairobi branch, which generated 36% of total sales. However, Q2 trend analysis reveals a critical shift in regional momentum. While Eldoret achieved strong 50% quarter-over-quarter growth, both Mombasa and Nakuru experienced severe contractions of 25% and 27%, respectively. In-store channels continue to dominate overall revenue. 

**Recommendation:** We recommend pausing incremental marketing spend in the saturated Nairobi market for H2. Instead, reallocate these funds to targeted recovery campaigns in Mombasa and Nakuru to diagnose and reverse the Q2 decline, while replicating Eldoret’s successful Q2 tactics. 

*Limitation: This analysis is based on aggregated POS data and does not account for external regional factors (e.g., local competitor promotions or supply chain disruptions) that may have influenced the Q2 drops.*

## Board Report
![Duka Board Report](reports/duka_board_report.png)