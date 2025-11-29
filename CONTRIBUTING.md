# Contributing to CarPool

Thank you for your interest in contributing to CarPool! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive feedback
- Respect different viewpoints and experiences

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in the Issues section
2. If not, create a new issue with:
   - Clear title and description
   - Steps to reproduce the bug
   - Expected vs. actual behavior
   - Screenshots (if applicable)
   - Environment details (OS, Python version, Django version)

### Suggesting Features

1. Check if the feature has already been suggested
2. Create a new issue with:
   - Clear description of the feature
   - Use cases and benefits
   - Potential implementation approach (if you have ideas)

### Pull Requests

1. **Fork the Repository**
   ```bash
   git clone https://github.com/your-username/CarPool.git
   cd CarPool
   ```

2. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```

3. **Make Your Changes**
   - Write clean, readable code
   - Follow existing code style
   - Add comments and docstrings where necessary
   - Update documentation if needed

4. **Test Your Changes**
   - Test all new functionality
   - Ensure existing tests still pass
   - Test edge cases

5. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "feat: add new feature description"
   ```
   
   Use conventional commit messages:
   - `feat:` for new features
   - `fix:` for bug fixes
   - `docs:` for documentation
   - `style:` for formatting
   - `refactor:` for code refactoring
   - `test:` for tests
   - `chore:` for maintenance

6. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Provide a clear title and description
   - Reference any related issues
   - Include screenshots for UI changes

## Development Setup

1. Follow the installation instructions in [INSTALLATION.md](INSTALLATION.md)
2. Create a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Set up the database
5. Run the development server: `python manage.py runserver`

## Coding Standards

### Python Code Style

- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and small
- Use type hints where appropriate

### Django Best Practices

- Use Django ORM instead of raw SQL when possible
- Follow Django's security best practices
- Use Django's built-in authentication when applicable
- Write tests for new features

### Frontend Code

- Use consistent indentation (2 or 4 spaces)
- Comment complex JavaScript logic
- Follow existing HTML/CSS structure
- Ensure responsive design

## Security Considerations

- Never commit sensitive information (passwords, API keys, etc.)
- Use environment variables for configuration
- Validate and sanitize user input
- Use Django's CSRF protection
- Follow OWASP security guidelines

## Testing

- Write unit tests for new features
- Test edge cases and error handling
- Ensure backward compatibility
- Test on different browsers (for frontend changes)

## Documentation

- Update README.md if adding new features
- Add docstrings to new functions/classes
- Update API documentation if endpoints change
- Keep CHANGELOG.md updated

## Questions?

If you have questions about contributing, please:
- Open an issue with the `question` label
- Check existing issues and discussions
- Review the codebase and documentation

Thank you for contributing to CarPool! 🚗✨

