#
# ~/.bashrc
#

# If not running interactively, don't do anything
[[ $- != *i* ]] && return

alias ls='ls --color=auto'
alias grep='grep --color=auto'
PS1='[\u@\h \W]\$ '


export PATH=$PATH:~/bin

eval "$(oh-my-posh init bash --config ~/terminal-theme/cloud.omp.json)"
. "$HOME/.cargo/env"


export GOPATH=$HOME/go
export PATH=$PATH:$GOPATH/bin

#if [[ -z "$TMUX" ]] && [ "$TERM" != "screen" ]; then
#    tmux attach-session -t default || tmux new-session -s default
#fi

[[ -f /usr/share/bash-preexec/bash-preexec.sh ]] && source /usr/share/bash-preexec/bash-preexec.sh

eval "$(atuin init bash)"

eval "$(zoxide init bash)"

