"""CLI interface for the Support Chatbot."""
import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markdown import Markdown
from datetime import datetime
from typing import Optional
import uuid

from kb_manager import KBArticle, KBArticleManager
from vector_search import VectorSearch
from chatbot import SupportChatbot
from config import Config

console = Console()


@click.group()
def cli():
    """Support Chatbot CLI - Manage KB articles and answer support questions."""
    pass


@cli.group()
def kb():
    """Manage knowledge base articles."""
    pass


@kb.command('add')
@click.option('--title', prompt='Article title', help='Title of the KB article')
@click.option('--content', prompt='Article content', help='Full content of the article')
@click.option('--category', prompt='Category', help='Article category (e.g., Technical, Billing)')
@click.option('--subcategory', help='Article subcategory')
@click.option('--tags', help='Comma-separated tags')
@click.option('--author', help='Article author')
@click.option('--product', help='Related product')
@click.option('--priority', type=click.Choice(['low', 'medium', 'high', 'critical']), default='medium')
def add_article(title, content, category, subcategory, tags, author, product, priority):
    """Add a new KB article."""
    try:
        article_id = f"KB-{uuid.uuid4().hex[:8].upper()}"
        
        article = KBArticle(
            article_id=article_id,
            title=title,
            content=content,
            category=category,
            subcategory=subcategory,
            tags=tags.split(',') if tags else [],
            author=author,
            product=product,
            priority=priority
        )
        
        kb_manager = KBArticleManager()
        if kb_manager.add_article(article):
            console.print(f"✓ Article added successfully with ID: [bold green]{article_id}[/bold green]")
            
            # Index in vector database
            console.print("Indexing article for search...")
            vector_search = VectorSearch()
            if vector_search.index_article(article):
                console.print("✓ Article indexed successfully")
            else:
                console.print("[yellow]Warning: Article added but indexing failed[/yellow]")
        else:
            console.print("[red]Error: Failed to add article[/red]")
            
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@kb.command('list')
@click.option('--category', help='Filter by category')
@click.option('--status', default='active', help='Filter by status')
def list_articles(category, status):
    """List all KB articles."""
    try:
        kb_manager = KBArticleManager()
        articles = kb_manager.list_articles(category=category, status=status)
        
        if not articles:
            console.print("[yellow]No articles found[/yellow]")
            return
        
        table = Table(title="Knowledge Base Articles")
        table.add_column("ID", style="cyan")
        table.add_column("Title", style="green")
        table.add_column("Category", style="magenta")
        table.add_column("Tags", style="blue")
        table.add_column("Created", style="yellow")
        
        for article in articles:
            table.add_row(
                article['id'],
                article['title'],
                article['category'],
                ", ".join(article.get('tags', [])),
                article.get('created_at', 'N/A')[:10]
            )
        
        console.print(table)
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@kb.command('view')
@click.argument('article_id')
def view_article(article_id):
    """View a specific KB article."""
    try:
        kb_manager = KBArticleManager()
        article = kb_manager.get_article(article_id)
        
        if not article:
            console.print(f"[red]Article {article_id} not found[/red]")
            return
        
        console.print(Panel(f"[bold]{article.title}[/bold]", style="green"))
        console.print(f"\n[cyan]ID:[/cyan] {article.article_id}")
        console.print(f"[cyan]Category:[/cyan] {article.category}")
        console.print(f"[cyan]Tags:[/cyan] {', '.join(article.tags)}")
        console.print(f"[cyan]Status:[/cyan] {article.status}")
        console.print(f"[cyan]Created:[/cyan] {article.created_at}")
        console.print("\n[bold]Content:[/bold]")
        console.print(Markdown(article.content))
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@kb.command('delete')
@click.argument('article_id')
@click.confirmation_option(prompt='Are you sure you want to delete this article?')
def delete_article(article_id):
    """Delete (archive) a KB article."""
    try:
        kb_manager = KBArticleManager()
        if kb_manager.delete_article(article_id):
            console.print(f"✓ Article {article_id} archived successfully")
        else:
            console.print(f"[red]Error: Article {article_id} not found[/red]")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@kb.command('reindex')
def reindex():
    """Reindex all KB articles for search."""
    try:
        console.print("Reindexing all articles...")
        vector_search = VectorSearch()
        count = vector_search.reindex_all_articles()
        console.print(f"✓ Successfully indexed {count} articles")
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@cli.command('ask')
@click.argument('question', required=False)
@click.option('--category', help='Filter by category')
@click.option('--interactive', '-i', is_flag=True, help='Start interactive chat mode')
def ask_question(question, category, interactive):
    """Ask a support question."""
    try:
        chatbot = SupportChatbot()
        
        if interactive:
            console.print(Panel("[bold]Interactive Support Chat[/bold]\nType 'exit' or 'quit' to end the session", 
                              style="blue"))
            conversation_history = []
            
            while True:
                user_input = console.input("\n[bold cyan]You:[/bold cyan] ")
                
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    console.print("[yellow]Goodbye![/yellow]")
                    break
                
                if not user_input.strip():
                    continue
                
                with console.status("[bold green]Thinking...[/bold green]"):
                    result = chatbot.answer_question(
                        user_input,
                        category=category,
                        conversation_history=conversation_history
                    )
                
                # Display answer
                console.print(f"\n[bold green]Assistant:[/bold green]")
                console.print(Markdown(result['answer']))
                
                # Display sources
                if result['sources']:
                    console.print(f"\n[dim]Sources (confidence: {result['confidence']}):[/dim]")
                    for source in result['sources']:
                        console.print(f"  • {source['title']} ({source['article_id']}) - {source['relevance']}")
                
                # Update conversation history
                conversation_history.append({"role": "user", "content": user_input})
                conversation_history.append({"role": "assistant", "content": result['answer']})
        
        else:
            if not question:
                console.print("[red]Error: Please provide a question or use --interactive mode[/red]")
                return
            
            with console.status("[bold green]Searching knowledge base...[/bold green]"):
                result = chatbot.answer_question(question, category=category)
            
            # Display answer
            console.print(Panel("[bold]Answer[/bold]", style="green"))
            console.print(Markdown(result['answer']))
            
            # Display sources
            if result['sources']:
                console.print(f"\n[bold]Sources[/bold] (confidence: {result['confidence']}):")
                for source in result['sources']:
                    console.print(f"  • {source['title']} ({source['article_id']}) - {source['relevance']}")
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@cli.command('search')
@click.argument('query')
@click.option('--category', help='Filter by category')
@click.option('--limit', default=5, help='Maximum number of results')
def search_kb(query, category, limit):
    """Search knowledge base articles."""
    try:
        vector_search = VectorSearch()
        
        with console.status("[bold green]Searching...[/bold green]"):
            results = vector_search.search(query, n_results=limit, category_filter=category)
        
        if not results:
            console.print("[yellow]No articles found[/yellow]")
            return
        
        console.print(f"\n[bold]Found {len(results)} relevant articles:[/bold]\n")
        
        for i, result in enumerate(results, 1):
            console.print(Panel(
                f"[bold]{result['title']}[/bold]\n"
                f"[cyan]ID:[/cyan] {result['article_id']} | "
                f"[cyan]Category:[/cyan] {result['category']} | "
                f"[cyan]Relevance:[/cyan] {result['relevance_score']:.2%}\n\n"
                f"{result['content_preview']}",
                title=f"Result {i}",
                border_style="blue"
            ))
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@cli.command('init')
def initialize():
    """Initialize the application (create directories, check config)."""
    try:
        from rich.progress import Progress, SpinnerColumn, TextColumn
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            
            task1 = progress.add_task("[cyan]Creating directories...", total=None)
            Config.ensure_directories()
            progress.update(task1, completed=True)
            console.print("✓ Directories created")
            
            task2 = progress.add_task("[cyan]Checking Ollama connection...", total=None)
            try:
                import ollama
                client = ollama.Client(host=Config.OLLAMA_BASE_URL)
                # Try to list models to verify connection
                models = client.list()
                progress.update(task2, completed=True)
                console.print(f"✓ Ollama connected (found {len(models.get('models', []))} models)")
                
                # Check if the configured model is available
                model_names = [m['name'] for m in models.get('models', [])]
                if not any(Config.OLLAMA_MODEL in name for name in model_names):
                    console.print(f"[yellow]Warning: Model '{Config.OLLAMA_MODEL}' not found[/yellow]")
                    console.print(f"[yellow]Available models: {', '.join(model_names) if model_names else 'None'}[/yellow]")
                    console.print(f"\n[cyan]To download the model, run:[/cyan]")
                    console.print(f"  ollama pull {Config.OLLAMA_MODEL}")
                else:
                    console.print(f"✓ Model '{Config.OLLAMA_MODEL}' is available")
                    
            except Exception as e:
                progress.update(task2, completed=True)
                console.print(f"[red]✗ Ollama not running or not accessible[/red]")
                console.print(f"[yellow]Error: {e}[/yellow]")
                console.print("\n[cyan]To start Ollama:[/cyan]")
                console.print("  1. Install Ollama: https://ollama.ai")
                console.print("  2. Run: ollama serve")
                console.print(f"  3. Download model: ollama pull {Config.OLLAMA_MODEL}")
            
            task3 = progress.add_task("[cyan]Loading embedding model...", total=None)
            try:
                from sentence_transformers import SentenceTransformer
                _ = SentenceTransformer(Config.EMBEDDING_MODEL, cache_folder=str(Config.MODELS_DIR))
                progress.update(task3, completed=True)
                console.print(f"✓ Embedding model '{Config.EMBEDDING_MODEL}' loaded")
            except Exception as e:
                progress.update(task3, completed=True)
                console.print(f"[yellow]Warning: Could not load embedding model: {e}[/yellow]")
        
        console.print("\n[bold green]Setup complete![/bold green]")
        console.print("\n[bold]Next steps:[/bold]")
        console.print("1. Start Ollama (if not running): [cyan]ollama serve[/cyan]")
        console.print(f"2. Ensure model is available: [cyan]ollama pull {Config.OLLAMA_MODEL}[/cyan]")
        console.print("3. Add sample KB articles: [cyan]python populate_sample_data.py[/cyan]")
        console.print("4. Add your own articles: [cyan]python cli.py kb add[/cyan]")
        console.print("5. Ask questions: [cyan]python cli.py ask 'your question'[/cyan]")
        console.print("6. Interactive chat: [cyan]python cli.py ask --interactive[/cyan]")
        
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


if __name__ == '__main__':
    cli()
