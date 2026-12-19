#  Licensed Materials - Property of IBM (c) Copyright IBM Corp. 2024,2026 All Rights Reserved.

#  US Government Users Restricted Rights - Use, duplication or disclosure restricted by GSA ADP Schedule Contract with
#  IBM Corp.

#  DISCLAIMER OF WARRANTIES :

#  Permission is granted to copy and modify this Sample code, and to distribute modified versions provided that both the
#  copyright notice, and this permission notice and warranty disclaimer appear in all copies and modified versions.

#  THIS SAMPLE CODE IS LICENSED TO YOU AS-IS. IBM AND ITS SUPPLIERS AND LICENSORS DISCLAIM ALL WARRANTIES, EITHER
#  EXPRESS OR IMPLIED, IN SUCH SAMPLE CODE, INCLUDING THE WARRANTY OF NON-INFRINGEMENT AND THE IMPLIED WARRANTIES OF
#  MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE. IN NO EVENT WILL IBM OR ITS LICENSORS OR SUPPLIERS BE LIABLE FOR
#  ANY DAMAGES ARISING OUT OF THE USE OF OR INABILITY TO USE THE SAMPLE CODE, DISTRIBUTION OF THE SAMPLE CODE, OR
#  COMBINATION OF THE SAMPLE CODE WITH ANY OTHER CODE. IN NO EVENT SHALL IBM OR ITS LICENSORS AND SUPPLIERS BE LIABLE
#  FOR ANY LOST REVENUE, LOST PROFITS OR DATA, OR FOR DIRECT, INDIRECT, SPECIAL, CONSEQUENTIAL, INCIDENTAL OR PUNITIVE
#  DAMAGES, HOWEVER CAUSED AND REGARDLESS OF THE THEORY OF LIABILITY, EVEN IF IBM OR ITS LICENSORS OR SUPPLIERS HAVE
#  BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.

"""
Questionary Utilities

Provides safe wrappers around questionary prompts with graceful
cancellation handling — matching the pattern used in fncm-prerequisites.
"""

import sys
from typing import Any

import questionary
from rich import print
from rich.panel import Panel


def handle_cancelled_prompt(result: Any, exit_message: str = "Operation cancelled by user") -> Any:
    """Exit cleanly when a questionary .ask() returns None (Ctrl+C / ESC)."""
    if result is None:
        print()
        print(Panel.fit(
            f"[yellow]{exit_message}[/yellow]",
            border_style="yellow"
        ))
        print()
        sys.exit(0)
    return result


def safe_prompt(prompt_func, exit_message: str = "Operation cancelled by user", **kwargs) -> Any:
    """
    Execute a questionary prompt and handle cancellation automatically.

    Args:
        prompt_func: A questionary prompt class (e.g. questionary.text).
        exit_message: Message shown when the user cancels.
        **kwargs: Arguments forwarded to prompt_func.

    Returns:
        The prompt result if not cancelled.
    """
    try:
        result = prompt_func(**kwargs).ask()
        return handle_cancelled_prompt(result, exit_message)
    except KeyboardInterrupt:
        print()
        print(Panel.fit(
            f"[yellow]{exit_message}[/yellow]",
            border_style="yellow"
        ))
        print()
        sys.exit(0)
    except Exception as e:
        print()
        print(Panel.fit(
            f"[red]Error during prompt: {e}[/red]",
            border_style="red"
        ))
        print()
        sys.exit(1)
