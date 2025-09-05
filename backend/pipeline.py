import os, uuid
from datetime import datetime
from dotenv import load_dotenv
from loguru import logger
from typing import List, Union, Dict, Any
import pandas as pd

from .export_utils import save_as_pdf, save_as_markdown
from .charts import generate_ev_adoption_chart, generate_competitor_chart

load_dotenv()

def _ensure_data_dir():
    # Use project root as base directory
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(project_root, 'data')
    os.makedirs(data_dir, exist_ok=True)
    return data_dir

class Pipeline:
    def __init__(self):
        self.data_dir = _ensure_data_dir()

    def run(self, queries: Union[str, List[str]], mode: str = 'full') -> Dict[str, Any]:
        """
        Run the research pipeline for single or multiple queries.
        
        Args:
            queries: Single query string or list of query strings
            mode: Research mode ('full', 'quick', etc.)
            
        Returns:
            Dictionary containing research results and generated reports
        """
        job_id = str(uuid.uuid4())
        started = datetime.utcnow().isoformat() + 'Z'
        
        # Normalize queries to list
        if isinstance(queries, str):
            query_list = [queries]
            is_single_query = True
        else:
            query_list = queries
            is_single_query = False
            
        logger.info(f"Starting job {job_id} for {len(query_list)} queries: {query_list[:3]}{'...' if len(query_list) > 3 else ''}")
        
        # Process each query
        query_results = []
        for query in query_list:
            try:
                result = self._process_single_query(query, job_id, mode)
                query_results.append(result)
                logger.info(f"Processed query: {query}")
            except Exception as e:
                logger.error(f"Error processing query '{query}': {str(e)}")
                # Add error result for failed query
                query_results.append({
                    'query': query,
                    'success': False,
                    'error': str(e),
                    'executive_summary': f"Error processing query: {str(e)}",
                    'findings': [],
                    'critic_notes': "Query processing failed",
                    'references': []
                })
        
        # Combine results
        combined_result = self._combine_results(job_id, query_results, started, is_single_query)
        
        logger.info(f"Finished job {job_id}")
        return combined_result

    def _process_single_query(self, query: str, job_id: str, mode: str) -> Dict[str, Any]:
        """
        Process a single research query.
        
        Args:
            query: The research query
            job_id: Job identifier for file naming
            mode: Research mode
            
        Returns:
            Dictionary containing query results
        """
        # --- Agents (placeholders) ---
        # In production replace these with real agent calls (researcher, summarizer, critic)
        executive_summary = f"Executive summary for: {query}\nThis is a generated executive summary."
        findings = [
            {"title": "EV adoption growth", "value": "Strong growth expected"},
        ]
        critic_notes = "Critic: Basic checks passed (placeholder)."
        references = ["NITI Aayog EV Report 2023", "IEA Global EV Outlook 2024"]

        # Build markdown report for this query
        report_md = f"## Research Results for: {query}\n\n"
        report_md += "### Executive Summary\n\n" + executive_summary + "\n\n"
        report_md += "### Key Findings\n\n"
        for f in findings:
            report_md += f"- **{f['title']}**: {f['value']}\n"
        report_md += "\n### Critic Notes\n\n" + critic_notes + "\n\n"
        report_md += "### References\n\n" + "\n".join([f"- {r}" for r in references]) + "\n\n"

        return {
            'query': query,
            'success': True,
            'executive_summary': executive_summary,
            'findings': findings,
            'critic_notes': critic_notes,
            'references': references,
            'report_md': report_md
        }

    def _combine_results(self, job_id: str, query_results: List[Dict], started: str, is_single_query: bool) -> Dict[str, Any]:
        """
        Combine results from multiple queries into a comprehensive report.
        
        Args:
            job_id: Job identifier
            query_results: List of individual query results
            started: Job start timestamp
            is_single_query: Whether this was originally a single query
            
        Returns:
            Combined research results dictionary
        """
        successful_queries = [r for r in query_results if r['success']]
        failed_queries = [r for r in query_results if not r['success']]
        
        # Build combined markdown report
        if is_single_query:
            # Single query - use original format
            report_md = "# Market Research Report\n\n" + query_results[0]['report_md']
        else:
            # Multi-query - create comprehensive report
            report_md = "# Multi-Query Market Research Report\n\n"
            report_md += f"## Overview\n\nThis report covers {len(successful_queries)} research queries.\n\n"
            
            if failed_queries:
                report_md += f"**Note:** {len(failed_queries)} queries failed to process.\n\n"
            
            # Add results for each query
            for i, result in enumerate(query_results, 1):
                if result['success']:
                    report_md += f"### Query {i}: {result['query']}\n\n"
                    report_md += result['report_md']
                else:
                    report_md += f"### Query {i}: {result['query']} (FAILED)\n\n"
                    report_md += f"**Error:** {result['error']}\n\n"
            
            # Combined executive summary
            if successful_queries:
                combined_summary = "Combined Executive Summary:\n"
                for result in successful_queries:
                    combined_summary += f"- {result['query']}: {result['executive_summary'].split('.')[0]}.\n"
                report_md += f"## Combined Executive Summary\n\n{combined_summary}\n\n"

        # --- Visuals (mock data - could be enhanced for multi-query) ---
        years = [2020,2022,2024,2026,2028,2030]
        adoption_rates = [2,5,12,25,40,60]
        companies = ["Tata","Ola","BYD","MG","Tesla"]
        market_share = [35,25,15,15,10]

        chart1 = generate_ev_adoption_chart(years, adoption_rates, os.path.join(self.data_dir, f"{job_id}_ev_adoption.png"))
        chart2 = generate_competitor_chart(companies, market_share, os.path.join(self.data_dir, f"{job_id}_competitors.png"))

        # Tables
        policy_data = pd.DataFrame({
            "Policy": ["FAME-II","Battery Swapping","EV Subsidies"],
            "Year": [2022,2023,2024],
            "Impact": ["Boost adoption","Infra support","Reduce cost"]
        })
        competitor_data = pd.DataFrame({
            "Company": companies,
            "Market Share (%)": market_share,
            "CAGR (2020-2030)": ["25%","22%","18%","15%","30%"]
        })

        # Export PDF/MD with charts and tables
        pdf_path = save_as_pdf(report_md, charts=[chart1, chart2], tables=[policy_data, competitor_data], filename=os.path.join(self.data_dir, f"{job_id}_report.pdf"))
        md_path = save_as_markdown(report_md, filename=os.path.join(self.data_dir, f"{job_id}_report.md"))

        # Collect all queries for the result
        all_queries = [r['query'] for r in query_results]
        
        result = {
            "job_id": job_id,
            "queries": all_queries if not is_single_query else all_queries[0],
            "started": started,
            "report_markdown": report_md,
            "pdf_report": pdf_path,
            "md_report": md_path,
            "charts": [chart1, chart2],
            "tables": [policy_data.to_dict(orient='records'), competitor_data.to_dict(orient='records')],
            "query_results": query_results,
            "summary": {
                "total_queries": len(query_results),
                "successful_queries": len(successful_queries),
                "failed_queries": len(failed_queries)
            }
        }
        
        return result
