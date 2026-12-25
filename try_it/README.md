# Try it: hide a fault and let your AI look for it

The planted faults of the [benchmark](../benchmark/README.md) were chosen by an AI. That is its weak point. Here you choose.

```
python try_it/plant.py surprise      # a hidden fault, or none. Or edit mine() and use: python try_it/plant.py mine
```
Then give your AI agent the text in [PROMPT.md](PROMPT.md), with this repository as its working folder. When it has answered:
```
python try_it/plant.py answer
```
`jets.npz` holds 40,000 b jets from public CMS simulation (record 67992, CC0) with all particles inside them. With 20,000 jets per side a shift of the mean response shows up from about 0.3%.
