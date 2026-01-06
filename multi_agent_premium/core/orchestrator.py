"""
Orchestrator - Multi-Agent Coordinator
Coordinates workflow between Researcher, Writer, and Editor agents
"""

from typing import Dict, Any, Optional, List
from datetime import datetime
import json

from api_adapters import APIFactory, BaseAPIAdapter
from agents.researcher import ResearcherAgent
from agents.writer import WriterAgent
from agents.editor import EditorAgent

class Orchestrator:
    """Main coordinator for multi-agent content creation"""
    
    def __init__(
        self,
        api_adapter: Optional[BaseAPIAdapter] = None,
        max_iterations: int = 3
    ):
        """
        Initialize orchestrator with agents
        
        Args:
            api_adapter: API adapter to use (creates default if None)
            max_iterations: Maximum revision iterations
        """
        # Create or use provided API adapter
        self.api_adapter = api_adapter or APIFactory.create()
        
        # Initialize agents
        self.researcher = ResearcherAgent(api_adapter=self.api_adapter)
        self.writer = WriterAgent(api_adapter=self.api_adapter)
        self.editor = EditorAgent(api_adapter=self.api_adapter)
        
        # Configuration
        self.max_iterations = max_iterations
        
        # Workflow tracking
        self.current_workflow = None
        self.workflow_history: List[Dict] = []
        
    def create_content(
        self,
        topic: str,
        content_type: str = "blog_post",
        tone: str = "professional",
        word_count: Optional[int] = None,
        research_depth: str = "standard",
        auto_approve: bool = False
    ) -> Dict[str, Any]:
        """
        Complete content creation workflow
        
        Args:
            topic: Content topic
            content_type: Type of content
            tone: Writing tone
            word_count: Target word count
            research_depth: How deep to research
            auto_approve: Skip revision loop if True
            
        Returns:
            Dict with final content and workflow metadata
        """
        workflow_id = f"workflow_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        print(f"\n{'='*60}")
        print(f"🚀 Starting Content Creation Workflow: {workflow_id}")
        print(f"📝 Topic: {topic}")
        print(f"📄 Type: {content_type} | Tone: {tone}")
        print(f"{'='*60}\n")
        
        workflow = {
            "id": workflow_id,
            "topic": topic,
            "type": content_type,
            "started_at": datetime.now().isoformat(),
            "steps": []
        }
        
        # Step 1: Research
        print("🔍 STEP 1: Research Phase")
        print("-" * 40)
        research_result = self.researcher.research_topic(
            topic=topic,
            depth=research_depth
        )
        workflow["steps"].append({
            "phase": "research",
            "result": research_result
        })
        print(f"✅ Research completed\n")
        
        # Step 2: Initial Writing
        print("✍️  STEP 2: Writing Phase")
        print("-" * 40)
        write_result = self.writer.write_content(
            topic=topic,
            content_type=content_type,
            tone=tone,
            research_data=research_result["findings"],
            word_count=word_count
        )
        current_content = write_result["content"]
        workflow["steps"].append({
            "phase": "initial_write",
            "result": write_result
        })
        print(f"✅ Initial draft completed\n")
        
        # Step 3: Review and Revision Loop
        if not auto_approve:
            iteration = 0
            approved = False
            
            while iteration < self.max_iterations and not approved:
                iteration += 1
                print(f"📋 STEP 3.{iteration}: Editorial Review")
                print("-" * 40)
                
                review_result = self.editor.review_content(
                    content=current_content,
                    requirements={
                        "tone": tone,
                        "type": content_type,
                        "word_count": word_count
                    }
                )
                
                workflow["steps"].append({
                    "phase": f"review_iteration_{iteration}",
                    "result": review_result
                })
                
                print(f"Verdict: {review_result['verdict']}")
                
                if review_result["verdict"] == "APPROVE":
                    print(f"✅ Content approved!\n")
                    approved = True
                    break
                
                elif review_result["verdict"] == "REJECT":
                    print(f"❌ Content rejected. Starting over...\n")
                    # Start over with new approach
                    write_result = self.writer.write_content(
                        topic=topic,
                        content_type=content_type,
                        tone=tone,
                        research_data=research_result["findings"],
                        word_count=word_count
                    )
                    current_content = write_result["content"]
                    
                else:  # NEEDS_REVISION
                    print(f"🔄 Revising content...\n")
                    # Revise based on feedback
                    revised_content = self.writer.rewrite_section(
                        original=current_content,
                        instructions=review_result["feedback"]
                    )
                    current_content = revised_content
                    
                    workflow["steps"].append({
                        "phase": f"revision_{iteration}",
                        "content": revised_content
                    })
            
            if not approved and iteration >= self.max_iterations:
                print(f"⚠️  Max iterations reached. Using latest version.\n")
        
        # Finalize
        workflow["final_content"] = current_content
        workflow["completed_at"] = datetime.now().isoformat()
        workflow["status"] = "completed"
        
        self.workflow_history.append(workflow)
        
        print(f"{'='*60}")
        print(f"✅ Workflow Complete: {workflow_id}")
        print(f"{'='*60}\n")
        
        return workflow
    
    def get_agent_stats(self) -> Dict[str, Any]:
        """Get statistics for all agents"""
        return {
            "researcher": self.researcher.get_stats(),
            "writer": self.writer.get_stats(),
            "editor": self.editor.get_stats(),
        }
    
    def export_workflow(self, workflow: Dict[str, Any], filepath: str):
        """Export workflow to JSON file"""
        with open(filepath, 'w') as f:
            json.dump(workflow, f, indent=2)
        print(f"📁 Workflow exported to: {filepath}")
