# Zoth Flavor interactive shell profile (sourced by ~/.bashrc / ~/.zshrc)
case $- in
    *i*) ;;
    *) return 0 2>/dev/null || exit 0 ;;
esac

if [ -n "${BASH_VERSION:-}" ]; then
    export PS1='\[\e[1;33m\]🜂 zoth\[\e[0m\]@\[\e[1;36m\]\h\[\e[0m\]:\[\e[1;37m\]\w\[\e[1;33m\]\$\[\e[0m\] '
elif [ -n "${ZSH_VERSION:-}" ]; then
    PROMPT='%F{yellow}%B🜂 zoth%b%f@%F{cyan}%m%f:%F{white}%~%f%F{yellow}$%f '
fi

alias zflavor='zoth-flavor'
alias zstudio='zoth-studio --open'
alias zsec='zoth-sec'
alias zstatus='zoth-flavor status'
alias zrestore='zoth-flavor disable'
alias zgold='zoth-flavor mode gold'
alias zmatrix='zoth-flavor mode matrix'
alias zghost='zoth-flavor mode ghost'
alias zfetch='zoth-fastfetch'
