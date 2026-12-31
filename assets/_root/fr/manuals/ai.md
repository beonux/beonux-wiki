# Beonux AI

> Posez une question sans internet. Il reste éteint tant que vous ne l’installez pas.

Beonux AI answers questions on your computer. It is off until you set it up.

## Set it up

Open the launcher, type `Set Up Beonux AI` and press Enter. It asks before it downloads 1.12 GB, once. In a terminal it is:

```sh
beonux-assist setup
```

## Ask it

Open the launcher, type `?` and your question. In a terminal:

```sh
beonux-assist ask "How do I lock the screen?"
```

It can be wrong. What it says about Beonux comes from a sheet that we wrote; everything else comes from a small model.

## What it may do

It never changes a setting or runs a command. It reads no file of yours before you allow it, in System Settings or here:

```sh
beonux-assist policy
beonux-assist policy --allow-read true
beonux-assist policy --exclude "~/Private"
```

## Is it on?

```sh
systemctl --user status beonux-ai.service
```

`condition unmet` means that there is no model, so the assistant is off.

## It says that it does not know

Questions about Beonux need no model. Any other one does. Check the service above, then its messages:

```sh
journalctl --user -u beonux-ai.service -b
```

## The setup says that the download was damaged or changed

Its SHA-256 is not the expected one. Nothing was kept or started. Run the setup again. If it repeats, report it through the [security policy](https://github.com/beonux/beonux-ai/blob/bf2d3e6d2569c04893c5ffa5c6c518b5c6ea1eca/SECURITY.md).

## Turn it off and remove everything

```sh
systemctl --user disable --now beonux-ai.service
rm -r ~/.local/share/beonux/models ~/.config/beonux/ai-policy.json
```

If you installed Beonux AI from its source, run `sudo make uninstall` in that folder. It removes each program by its name.

## Come from another assistant

| You are used to | Here |
| :--- | :--- |
| An account and a website | No account. Type `?` in the launcher |
| Your questions are kept on a server | They stay on your computer. The launcher remembers your last 50 searches, questions among them, until you switch that off in System Settings, on the Launcher page |
| Long texts and programming | Too much for this small model. An online service or a larger model does it better |
| Ollama or LM Studio with models of your own | They work beside it. Beonux AI uses only its own model |
