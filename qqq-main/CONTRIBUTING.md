# Contributing to Human User Bot

Thank you for your interest in contributing to Human User Bot! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help create a welcoming environment for all contributors

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. If not, create a new issue with:
   - Clear, descriptive title
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details (Python version, OS, etc.)
   - Relevant logs or error messages

### Suggesting Features

1. Check existing issues for similar suggestions
2. Create a new issue describing:
   - The feature and its benefits
   - Potential implementation approach
   - Any alternative solutions considered

### Pull Requests

1. **Fork the repository** and create a new branch from `main`
2. **Make your changes** following the code style guidelines
3. **Test your changes** thoroughly
4. **Update documentation** if needed
5. **Commit your changes** with clear, descriptive messages
6. **Push to your fork** and submit a pull request

#### Pull Request Guidelines

- Keep changes focused and atomic
- Include tests for new features
- Update README.md for user-facing changes
- Follow existing code style and conventions
- Ensure all tests pass
- Add comments for complex logic

## Development Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd human-user-bot
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up your `.env` file from `.env.example`

5. Run the bot:
   ```bash
   python -m bot.main
   ```

## Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write docstrings for functions and classes
- Keep functions focused and single-purpose
- Use meaningful variable and function names

### Formatting

We use the following tools for code quality:

- **Black** for code formatting
- **isort** for import sorting
- **Ruff** for linting
- **mypy** for type checking

Run before committing:
```bash
# Format code
black bot/

# Sort imports
isort bot/

# Lint
ruff check bot/

# Type check
mypy bot/
```

## Project Structure

```
bot/
├── __init__.py       # Package initialization
├── main.py          # Entry point and message handlers
├── config.py        # Configuration management
├── behavior.py      # Human-like behavior simulation
├── history.py       # Database and conversation history
└── ai_handler.py    # OpenAI API integration
```

## Testing

- Write tests for new features
- Ensure existing tests pass
- Test edge cases and error conditions
- Test with different configurations

## Documentation

- Update README.md for user-facing changes
- Add docstrings to new functions/classes
- Comment complex logic
- Keep documentation up-to-date

## Commit Messages

Use clear, descriptive commit messages:

```
feat: Add new command for conversation export
fix: Resolve database connection timeout issue
docs: Update installation instructions
refactor: Simplify response generation logic
test: Add tests for behavior manager
```

Prefix types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `refactor`: Code refactoring
- `test`: Test additions or changes
- `chore`: Maintenance tasks

## Questions?

Feel free to:
- Open an issue for questions
- Start a discussion
- Reach out to maintainers

Thank you for contributing! 🎉
