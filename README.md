<h2 align="center">My Linux Mint dotfiles</h2>

### Overview
| Type                | Package name                                                                               |
| :------------------ | :----------------------------------------------------------------------------------------- |
| OS                  | [Linux Mint 27](https://linuxmint.com/)                                                    |
| Desktop Environment | [Cinnamon](https://github.com/linuxmint/cinnamon) (X11)                                    |
| Theme               | Mint-Y-Dark-Purple, Mint-Y-Purple icons, Bibata-Modern-Classic cursor                      |
| Font                | [Inter](https://rsms.me/inter/), [JetBrainsMono Nerd Font](https://www.nerdfonts.com/)     |
| Shell               | [zsh](https://zsh.sourceforge.io/), [oh-my-zsh](https://ohmyz.sh/) with the `mizuki` theme |
| Terminal            | [kitty](https://sw.kovidgoyal.net/kitty/), [alacritty](https://alacritty.org/)             |
| Text Editor         | [vscode](https://github.com/microsoft/vscode)                                              |
| File Manager        | [nemo](https://github.com/linuxmint/nemo)                                                  |
| Keyboard            | [ibus-unikey](https://github.com/vn-input/ibus-unikey)                                     |

### Zsh

Install oh-my-zsh first, then the two plugins used in `.zshrc`:

```sh
git clone https://github.com/zsh-users/zsh-autosuggestions ~/.oh-my-zsh/custom/plugins/zsh-autosuggestions
git clone https://github.com/zsh-users/zsh-syntax-highlighting ~/.oh-my-zsh/custom/plugins/zsh-syntax-highlighting
```

### Cinnamon settings

Restore:

```sh
dconf load /org/cinnamon/ < .config/cinnamon/cinnamon.dconf
```

Paths under `/home/winky` in `.zshrc` and `cinnamon.dconf` need changing for another username.
