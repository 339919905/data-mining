# -*- coding: utf-8 -*-


import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime, timedelta
import numpy as np
import matplotlib.dates as mdates
from matplotlib.patches import Rectangle

# 设置中文字体支持 (如果需要)
plt.rcParams['font.size'] = 10
plt.rcParams['figure.figsize'] = (16, 10)

class ProjectGanttChart:
    """
    项目甘特图类
    Project Gantt Chart Class
    
    功能:
    - 创建详细的项目时间线
    - 显示任务依赖关系
    - 突出关键里程碑
    - 展示团队分工
    """
    
    def __init__(self, project_start_date=None):
        if project_start_date is None:
            self.project_start = datetime(2025, 9, 1)  # 项目开始日期
        else:
            self.project_start = project_start_date
        
        self.tasks = []
        self.milestones = []
        self.team_colors = {
            'Data Mining Team': '#FF6B6B',      # 红色 - 数据挖掘团队
            'Text Analysis Team': '#4ECDC4',    # 青色 - 文本分析团队  
            'UI/UX Team': '#45B7D1',           # 蓝色 - 界面团队
            'Project Manager': '#96CEB4',       # 绿色 - 项目经理
            'Users/Stakeholders': '#FECA57',    # 黄色 - 用户/利益相关者
            'Quality Assurance': '#FF9FF3',     # 粉色 - 质量保证
            'Research Team': '#A8E6CF'          # 浅绿 - 研究团队
        }
    
    def add_task(self, name, start_offset_days, duration_days, team, dependencies=None, is_critical=False):
        """
        添加任务到甘特图
        Add task to Gantt chart
        
        参数:
        name: 任务名称
        start_offset_days: 从项目开始的天数偏移
        duration_days: 任务持续天数
        team: 负责团队
        dependencies: 依赖任务列表
        is_critical: 是否为关键路径任务
        """
        task = {
            'name': name,
            'start_date': self.project_start + timedelta(days=start_offset_days),
            'end_date': self.project_start + timedelta(days=start_offset_days + duration_days),
            'duration': duration_days,
            'team': team,
            'dependencies': dependencies or [],
            'is_critical': is_critical
        }
        self.tasks.append(task)
    
    def add_milestone(self, name, date_offset_days, description):
        """
        添加里程碑
        Add milestone
        """
        milestone = {
            'name': name,
            'date': self.project_start + timedelta(days=date_offset_days),
            'description': description
        }
        self.milestones.append(milestone)
    
    def create_university_education_project_plan(self):
        """
        创建大学教育改进项目的完整计划
        Create complete university education improvement project plan
        """
        print("正在创建项目计划... / Creating project plan...")
        
        # Phase 1: 项目启动和需求分析 (Project Initiation & Requirements Analysis)
        self.add_task("Project Kickoff Meeting", 0, 2, "Project Manager", is_critical=True)
        self.add_task("Stakeholder Requirements Gathering", 2, 5, "Research Team", is_critical=True)
        self.add_task("Literature Review & Baseline Research", 3, 10, "Research Team")
        self.add_task("Technical Architecture Design", 7, 7, "Data Mining Team", is_critical=True)
        self.add_task("User Story Creation", 5, 4, "Users/Stakeholders")
        
        # Milestone 1
        self.add_milestone("Requirements Finalized", 14, "All requirements documented and approved")
        
        # Phase 2: 数据收集和准备 (Data Collection & Preparation)
        self.add_task("Data Collection Strategy", 14, 3, "Data Mining Team", is_critical=True)
        self.add_task("Ethics Approval Process", 15, 7, "Project Manager")
        self.add_task("Student Data Acquisition", 17, 10, "Data Mining Team", is_critical=True)
        self.add_task("Course Feedback Collection", 20, 8, "Text Analysis Team", is_critical=True)
        self.add_task("Data Privacy & Security Setup", 22, 5, "Quality Assurance")
        
        # Milestone 2
        self.add_milestone("Data Collection Complete", 28, "All required data collected and secured")
        
        # Phase 3: 数据预处理和探索 (Data Preprocessing & Exploration)
        self.add_task("Data Cleaning & Validation", 28, 6, "Data Mining Team", is_critical=True)
        self.add_task("Text Preprocessing Pipeline", 30, 5, "Text Analysis Team", is_critical=True)
        self.add_task("Exploratory Data Analysis", 34, 4, "Research Team")
        self.add_task("Feature Engineering", 35, 7, "Data Mining Team", is_critical=True)
        
        # Milestone 3
        self.add_milestone("Data Ready for Analysis", 42, "Clean, processed data available")
        
        # Phase 4: 模型开发和训练 (Model Development & Training)
        self.add_task("Classification Model Development", 42, 8, "Data Mining Team", is_critical=True)
        self.add_task("Clustering Analysis Implementation", 45, 6, "Data Mining Team")
        self.add_task("Sentiment Analysis Model", 42, 7, "Text Analysis Team", is_critical=True)
        self.add_task("NLP Pipeline Development", 49, 5, "Text Analysis Team")
        self.add_task("Model Performance Optimization", 50, 6, "Data Mining Team", is_critical=True)
        
        # Milestone 4
        self.add_milestone("Models Trained & Validated", 56, "All ML models ready for integration")
        
        # Phase 5: 系统集成和开发 (System Integration & Development)
        self.add_task("Dashboard UI/UX Design", 35, 12, "UI/UX Team")
        self.add_task("Backend API Development", 56, 8, "Data Mining Team", is_critical=True)
        self.add_task("Frontend Implementation", 47, 10, "UI/UX Team", is_critical=True)
        self.add_task("Model Integration", 64, 5, "Data Mining Team", is_critical=True)
        self.add_task("Reporting System Development", 60, 7, "UI/UX Team")
        
        # Milestone 5
        self.add_milestone("System Integration Complete", 69, "All components integrated successfully")
        
        # Phase 6: 测试和验证 (Testing & Validation)
        self.add_task("Unit Testing", 69, 4, "Quality Assurance")
        self.add_task("System Integration Testing", 73, 5, "Quality Assurance", is_critical=True)
        self.add_task("User Acceptance Testing", 75, 7, "Users/Stakeholders", is_critical=True)
        self.add_task("Performance Testing", 78, 3, "Quality Assurance")
        self.add_task("Security Testing", 80, 3, "Quality Assurance")
        
        # Milestone 6
        self.add_milestone("Testing Complete", 83, "System tested and validated")
        
        # Phase 7: 部署和培训 (Deployment & Training)
        self.add_task("Production Environment Setup", 83, 4, "Data Mining Team", is_critical=True)
        self.add_task("System Deployment", 87, 2, "Data Mining Team", is_critical=True)
        self.add_task("User Training Materials", 85, 5, "UI/UX Team")
        self.add_task("Staff Training Sessions", 89, 4, "Project Manager")
        self.add_task("Go-Live Support", 91, 7, "Data Mining Team", is_critical=True)
        
        # Milestone 7
        self.add_milestone("System Go-Live", 91, "System deployed and operational")
        
        # Phase 8: 监控和评估 (Monitoring & Evaluation)
        self.add_task("Performance Monitoring Setup", 98, 3, "Quality Assurance")
        self.add_task("Initial Impact Assessment", 105, 7, "Research Team", is_critical=True)
        self.add_task("Stakeholder Feedback Collection", 110, 5, "Users/Stakeholders")
        self.add_task("System Optimization", 112, 6, "Data Mining Team")
        self.add_task("Final Evaluation Report", 115, 7, "Research Team", is_critical=True)
        
        # Final Milestone
        self.add_milestone("Project Complete", 122, "Final deliverables submitted")
        
        print(f"✓ 项目计划创建完成: {len(self.tasks)} 个任务, {len(self.milestones)} 个里程碑")
        print(f"✓ Project plan created: {len(self.tasks)} tasks, {len(self.milestones)} milestones")
    
    def generate_gantt_chart(self, save_path='workplan_diagram_gantt_chart.png'):
        """
        生成甘特图可视化
        Generate Gantt chart visualization
        """
        print("正在生成甘特图... / Generating Gantt chart...")
        
        # 创建图形
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(20, 14), 
                                      gridspec_kw={'height_ratios': [4, 1]})
        
        # 主甘特图
        y_pos = np.arange(len(self.tasks))
        
        # 绘制任务条
        for i, task in enumerate(self.tasks):
            start_date = task['start_date']
            duration = task['duration']
            team = task['team']
            is_critical = task['is_critical']
            
            # 选择颜色
            color = self.team_colors.get(team, '#CCCCCC')
            
            # 绘制任务条
            bar = ax1.barh(i, duration, left=start_date, height=0.6, 
                          color=color, alpha=0.8 if not is_critical else 1.0,
                          edgecolor='black' if is_critical else 'white',
                          linewidth=2 if is_critical else 1)
            
            # 添加任务名称
            ax1.text(start_date + timedelta(days=duration/2), i, 
                    task['name'][:25] + ('...' if len(task['name']) > 25 else ''),
                    ha='center', va='center', fontweight='bold' if is_critical else 'normal',
                    fontsize=8, color='white' if not is_critical else 'black')
        
        # 绘制里程碑
        for milestone in self.milestones:
            ax1.axvline(x=milestone['date'], color='red', linestyle='--', linewidth=2, alpha=0.7)
            ax1.text(milestone['date'], len(self.tasks), milestone['name'], 
                    rotation=45, ha='left', va='bottom', fontweight='bold', 
                    color='red', fontsize=9)
        
        # 设置y轴
        ax1.set_yticks(y_pos)
        ax1.set_yticklabels([f"{task['team']}\n{task['name'][:20]}" for task in self.tasks], 
                           fontsize=8)
        ax1.invert_yaxis()
        
        # 设置x轴 (时间轴)
        ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
        ax1.xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        # 添加网格
        ax1.grid(True, alpha=0.3)
        ax1.set_xlabel('Timeline', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Tasks', fontsize=12, fontweight='bold')
        ax1.set_title('WORKPLAN DIAGRAM: Data Mining and Text Analytics Project\\n'
                     'CRISP-DM Methodology - University Student Education Focus', 
                     fontsize=16, fontweight='bold', pad=20)
        
        # 团队图例 (下方子图)
        ax2.set_xlim(0, 10)
        ax2.set_ylim(0, 2)
        ax2.axis('off')
        
        # 创建团队图例
        legend_items = []
        x_pos = 0
        y_pos = 1.5
        
        for i, (team, color) in enumerate(self.team_colors.items()):
            if i % 4 == 0 and i > 0:  # 每4个换行
                y_pos -= 0.5
                x_pos = 0
            
            # 绘制颜色块
            rect = Rectangle((x_pos, y_pos-0.1), 0.3, 0.2, facecolor=color, alpha=0.8)
            ax2.add_patch(rect)
            
            # 添加文本
            ax2.text(x_pos + 0.4, y_pos, team, fontsize=10, va='center')
            
            x_pos += 2.5
        
        ax2.set_title('Team Responsibilities & Color Legend', fontsize=12, fontweight='bold')
        
        # 添加关键路径说明
        ax2.text(0, 0.5, '● Critical Path Tasks (Bold borders)', 
                fontsize=10, fontweight='bold', color='red')
        ax2.text(0, 0.2, '-- Milestones (Red dashed lines)', 
                fontsize=10, fontweight='bold', color='red')
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
        
        print(f"✓ 甘特图已保存至: {save_path}")
        print(f"✓ Gantt chart saved to: {save_path}")
    
    def generate_project_summary_table(self):
        """
        生成项目摘要表格
        Generate project summary table
        """
        # 按阶段分组任务
        phases = {
            'Phase 1: Initiation & Requirements': [t for t in self.tasks if t['start_date'] <= self.project_start + timedelta(days=14)],
            'Phase 2: Data Collection': [t for t in self.tasks if self.project_start + timedelta(days=14) < t['start_date'] <= self.project_start + timedelta(days=28)],
            'Phase 3: Data Preprocessing': [t for t in self.tasks if self.project_start + timedelta(days=28) < t['start_date'] <= self.project_start + timedelta(days=42)],
            'Phase 4: Model Development': [t for t in self.tasks if self.project_start + timedelta(days=42) < t['start_date'] <= self.project_start + timedelta(days=56)],
            'Phase 5: System Integration': [t for t in self.tasks if self.project_start + timedelta(days=35) < t['start_date'] <= self.project_start + timedelta(days=69)],
            'Phase 6: Testing & Validation': [t for t in self.tasks if self.project_start + timedelta(days=69) < t['start_date'] <= self.project_start + timedelta(days=83)],
            'Phase 7: Deployment': [t for t in self.tasks if self.project_start + timedelta(days=83) < t['start_date'] <= self.project_start + timedelta(days=98)],
            'Phase 8: Monitoring & Evaluation': [t for t in self.tasks if t['start_date'] > self.project_start + timedelta(days=98)]
        }
        
        # 创建摘要表
        summary_data = []
        for phase_name, phase_tasks in phases.items():
            if phase_tasks:  # 只包含有任务的阶段
                total_duration = sum(t['duration'] for t in phase_tasks)
                teams_involved = list(set(t['team'] for t in phase_tasks))
                critical_tasks = sum(1 for t in phase_tasks if t['is_critical'])
                
                summary_data.append({
                    'Phase': phase_name,
                    'Tasks': len(phase_tasks),
                    'Duration (days)': total_duration,
                    'Teams Involved': ', '.join(teams_involved[:2]) + ('...' if len(teams_involved) > 2 else ''),
                    'Critical Tasks': critical_tasks
                })
        
        summary_df = pd.DataFrame(summary_data)
        
        # 保存摘要表
        summary_df.to_csv('project_phases_summary.csv', index=False)
        print("✓ 项目阶段摘要表已保存至: project_phases_summary.csv")
        print("✓ Project phases summary saved to: project_phases_summary.csv")
        
        return summary_df
    
    def export_project_data(self):
        """
        导出项目数据供报告使用
        Export project data for report use
        """
        # 创建任务详情DataFrame
        tasks_data = []
        for i, task in enumerate(self.tasks):
            tasks_data.append({
                'Task_ID': f'T{i+1:03d}',
                'Task_Name': task['name'],
                'Start_Date': task['start_date'].strftime('%Y-%m-%d'),
                'End_Date': task['end_date'].strftime('%Y-%m-%d'),
                'Duration_Days': task['duration'],
                'Responsible_Team': task['team'],
                'Is_Critical_Path': task['is_critical'],
                'Dependencies': ', '.join(task['dependencies']) if task['dependencies'] else 'None'
            })
        
        tasks_df = pd.DataFrame(tasks_data)
        tasks_df.to_csv('project_tasks_detailed.csv', index=False)
        
        # 创建里程碑DataFrame
        milestones_data = []
        for i, milestone in enumerate(self.milestones):
            milestones_data.append({
                'Milestone_ID': f'M{i+1:02d}',
                'Milestone_Name': milestone['name'],
                'Target_Date': milestone['date'].strftime('%Y-%m-%d'),
                'Description': milestone['description']
            })
        
        milestones_df = pd.DataFrame(milestones_data)
        milestones_df.to_csv('project_milestones.csv', index=False)
        
        print("✓ 详细项目数据已导出:")
        print("✓ Detailed project data exported:")
        print("  - project_tasks_detailed.csv")
        print("  - project_milestones.csv")
        
        return tasks_df, milestones_df

def main():
    """
    主函数: 生成完整的项目甘特图和相关文档
    Main function: Generate complete project Gantt chart and related documents
    """
    print("=== 项目甘特图生成器 ===")
    print("=== Project Gantt Chart Generator ===")
    print(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # 创建甘特图实例
        gantt = ProjectGanttChart()
        
        # 创建项目计划
        gantt.create_university_education_project_plan()
        
        # 生成甘特图
        gantt.generate_gantt_chart('university_education_project_gantt.png')
        
        # 生成项目摘要表
        summary_df = gantt.generate_project_summary_table()
        print("\n项目阶段摘要 / Project Phases Summary:")
        print(summary_df.to_string(index=False))
        
        # 导出详细数据
        tasks_df, milestones_df = gantt.export_project_data()
        
        print("\n" + "="*60)
        print("甘特图生成完成! / Gantt Chart Generation Complete!")
        print("="*60)
        print("生成的文件 / Generated Files:")
        print("1. university_education_project_gantt.png - 主甘特图")
        print("2. project_phases_summary.csv - 项目阶段摘要")  
        print("3. project_tasks_detailed.csv - 详细任务列表")
        print("4. project_milestones.csv - 里程碑列表")
        print("="*60)
        
        # 项目统计信息
        total_duration = (gantt.tasks[-1]['end_date'] - gantt.project_start).days
        total_teams = len(set(task['team'] for task in gantt.tasks))
        critical_tasks = sum(1 for task in gantt.tasks if task['is_critical'])
        
        print(f"项目总时长: {total_duration} 天 / Total Project Duration: {total_duration} days")
        print(f"涉及团队数: {total_teams} 个 / Teams Involved: {total_teams}")
        print(f"关键路径任务: {critical_tasks} 个 / Critical Path Tasks: {critical_tasks}")
        print(f"总任务数: {len(gantt.tasks)} 个 / Total Tasks: {len(gantt.tasks)}")
        print(f"里程碑数: {len(gantt.milestones)} 个 / Milestones: {len(gantt.milestones)}")
        
    except Exception as e:
        print(f"错误: {str(e)} / Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()