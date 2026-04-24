import ROOT

h = ROOT.TH1F("h", "Histogram", 80, 0, 10)

for i in range(500):
    h.Fill(ROOT.gRandom.Gaus(5, 1))

print("Entries:", h.GetEntries())
