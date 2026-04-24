import ROOT

h = ROOT.TH1F("h", "Histogram", 50, 0, 10)

for i in range(1000):
    h.Fill(ROOT.gRandom.Gaus(5, 1))

print("Entries:", h.GetEntries())
