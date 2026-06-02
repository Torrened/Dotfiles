# ~/.zshrc

[[ -o interactive ]] || return

# Aliases
alias ls='eza --color=auto'
alias grep='grep --color=auto'
alias cat='bat'
# Prompt
PROMPT='[%n@%m %1~]%# '

# Paths
export PATH=$PATH:~/bin
export GOPATH=$HOME/go
export PATH=$PATH:$GOPATH/bin

# Tool Initializations
command -v oh-my-posh &>/dev/null && eval "$(oh-my-posh init zsh --config ~/terminal-theme/cloud.omp.json)"
[ -f "$HOME/.cargo/env" ] && source "$HOME/.cargo/env"

# Modern Tools
command -v atuin  &>/dev/null && eval "$(atuin init zsh)"
command -v zoxide &>/dev/null && eval "$(zoxide init zsh)"

# Auto-suggestions
source /usr/share/zsh/plugins/zsh-autosuggestions/zsh-autosuggestions.zsh

# Command-not-found handler (Arch)
source /usr/share/doc/pkgfile/command-not-found.zsh

# Reset exit code for prompt
true

# Syntax highlighting (MUST BE LAST)
source /usr/share/zsh/plugins/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh

# opencode
export PATH=/home/freakyice/.opencode/bin:$PATH
