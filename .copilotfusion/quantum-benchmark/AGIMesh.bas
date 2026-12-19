Attribute VB_Name = "AGIMesh"
Option Explicit

Private Const BG As Long = &H160B07        ' RGB(7,11,22)
Private Const FG As Long = &HFFF7F0        ' RGB(240,247,255)
Private Const MUTED As Long = &HD1B39F     ' RGB(159,179,209)
Private Const ACCENT As Long = &HD3D322    ' RGB(34,211,211)

Private pres As Presentation

Private Function NewSlide(title As String, Optional subtitle As String = "") As Slide
    Dim s As Slide
    Set s = pres.Slides.AddSlide(pres.Slides.Count + 1, pres.SlideMaster.CustomLayouts(7))
    s.FollowMasterBackground = msoFalse
    s.Background.Fill.ForeColor.RGB = BG
    AddText s, title, 0.6, 0.4, 12.1, 0.9, 32, FG, True
    If subtitle <> "" Then AddText s, subtitle, 0.6, 1.3, 12.1, 0.8, 16, MUTED, False
    Set NewSlide = s
End Function

Private Function AddText(s As Slide, txt As String, x As Single, y As Single, w As Single, h As Single, _
                         sz As Single, col As Long, bld As Boolean) As Shape
    Dim sh As Shape
    Set sh = s.Shapes.AddTextbox(msoTextOrientationHorizontal, x * 72, y * 72, w * 72, h * 72)
    With sh.TextFrame.TextRange
        .Text = txt
        .Font.Size = sz
        .Font.Color.RGB = col
        .Font.Bold = bld
        .Font.Name = "Calibri"
    End With
    sh.TextFrame.WordWrap = msoTrue
    Set AddText = sh
End Function

Private Sub Card(s As Slide, head As String, body As String, x As Single, y As Single, w As Single, h As Single)
    Dim sh As Shape
    Set sh = s.Shapes.AddShape(msoShapeRoundedRectangle, x * 72, y * 72, w * 72, h * 72)
    sh.Fill.ForeColor.RGB = RGB(18, 27, 48)
    sh.Line.ForeColor.RGB = ACCENT
    With sh.TextFrame.TextRange
        .Text = head & vbCr & body
        .Font.Color.RGB = FG
        .Font.Size = 14
        .ParagraphFormat.Alignment = ppAlignLeft
        .Paragraphs(1).Font.Bold = True
        .Paragraphs(1).Font.Size = 18
        .Paragraphs(1).Font.Color.RGB = ACCENT
    End With
End Sub

Sub BuildDeck()
    Dim s As Slide, i As Long
    Set pres = Presentations.Add
    pres.PageSetup.SlideWidth = 13.333 * 72
    pres.PageSetup.SlideHeight = 7.5 * 72

    ' ---- Slide 1: Title
    Set s = NewSlide("")
    s.Shapes(1).Delete
    AddText s, "Windows-AGI-Mesh Benchmark", 4.2, 1.6, 4.9, 0.4, 12, MUTED, True
    With AddText(s, "The AGI Mesh Quantum-Capability Leaderboard", 2.2, 2.1, 8.9, 2.5, 46, FG, True)
        .TextFrame.TextRange.ParagraphFormat.Alignment = ppAlignCenter
        .TextFrame.TextRange.Find("Quantum-Capability").Font.Color.RGB = ACCENT
    End With
    With AddText(s, "Ranking the Windows-AGI-Mesh benchmark " & ChrW(8212) & " built from the repository" & ChrW(8217) & "s real ACI data", 3.2, 5.1, 6.9, 0.9, 18, MUTED, False)
        .TextFrame.TextRange.ParagraphFormat.Alignment = ppAlignCenter
    End With
    AddText s, "Source repository: github.com/alexandrepedrosaai/Windows-AGI-Mesh (branch main)", 0.6, 6.95, 8, 0.3, 10, MUTED, False
    AddText s, "December 2026", 10.5, 6.95, 2.2, 0.3, 10, MUTED, False

    ' ---- Slide 2
    Set s = NewSlide("What We Were Asked to Rank", "The goal is a leaderboard from the repo's quantum benchmark " & ChrW(8212) & " but the exact requested folder was not found, so we ground the ranking in the benchmark that actually exists. [4]")
    Card s, "1  Request", "Rank the quantum benchmark", 0.6, 2.4, 3.9, 1.3
    Card s, "2  Path Not Found", "No .copilotfusion folder", 4.7, 2.4, 3.9, 1.3
    Card s, "3  Ground in Real Benchmark", "ACI in Capability.md", 8.8, 2.4, 3.9, 1.3
    AddText s, "Request: build a leaderboard from .copilotfusion/quantum-benchmark, examining all files and subfiles in .copilotfusion" & vbCr & _
        "Finding: the root holds .github, Azure, docs, benchmarks, WSL and more " & ChrW(8212) & " but no .copilotfusion and no quantum-benchmark" & vbCr & _
        "Direct GitHub API and raw-file access were blocked here; no .copilotfusion path appears in any index" & vbCr & _
        "Decision: build from the REAL benchmark the repo DOES publish " & ChrW(8212) & " the AGI Capability Index in benchmarks/Capability.md and the Q# benchmark in docs/ [3]", _
        0.6, 4.0, 12.1, 3, 15, FG, False

    ' ---- Slide 3
    Set s = NewSlide("The Real Benchmark Behind the Mesh", "Windows-AGI-Mesh measures an orchestration layer, not a single model " & ChrW(8212) & " producing the AGI Capability Index (ACI). [1]")
    Card s, "AGI Mesh", "orchestration" & vbCr & "GPT " & ChrW(183) & " Gemini " & ChrW(183) & " Grok " & ChrW(183) & " DeepSeek " & ChrW(183) & " MAI", 0.6, 2.3, 5.2, 2.2
    Card s, "ACI", "Capability Index", 6.2, 2.3, 2.4, 2.2
    Card s, "Six capability dimensions measured", "Reasoning " & ChrW(183) & " Tool utilization " & ChrW(183) & " Memory retention" & vbCr & "Self-correction " & ChrW(183) & " Agent coordination " & ChrW(183) & " Consensus stability", 8.9, 2.3, 3.9, 2.2
    AddText s, "Evaluates a polymorphic orchestration layer that selects, coordinates, and audits engines " & ChrW(8212) & " " & ChrW(8220) & "intelligence emerges from the mesh as a whole." & ChrW(8221) & vbCr & _
        "The mesh routes across models " & ChrW(8212) & " GPT, Gemini, Grok, DeepSeek, MAI, and future engines.", 0.6, 4.9, 12.1, 1.8, 16, FG, False

    ' ---- Slide 4
    Set s = NewSlide("The Scoring Methodology", "Every leaderboard needs transparent rules " & ChrW(8212) & " here is exactly how the repo computes its aggregate score. [2]")
    AddText s, "Aggregate Benchmark v0.1 " & ChrW(8212) & " Four Weighted Operational Dimensions", 0.6, 2.2, 12, 0.4, 18, ACCENT, True
    Card s, "40%", "Task Accuracy", 0.6, 2.8, 2.9, 1.4
    Card s, "25%", "Transfer Retention", 3.7, 2.8, 2.9, 1.4
    Card s, "25%", "Tool Safety", 6.8, 2.8, 2.9, 1.4
    Card s, "10%", "Run Reproducibility", 9.9, 2.8, 2.8, 1.4
    AddText s, "How the Aggregate Score Is Computed", 0.6, 4.4, 12, 0.4, 18, ACCENT, True
    Card s, "1", "Measure dimensions", 0.6, 4.9, 2.9, 0.9
    Card s, "2", "Apply weights", 3.7, 4.9, 2.9, 0.9
    Card s, "3", "Sum contributions", 6.8, 4.9, 2.9, 0.9
    Card s, "4", "Emit BenchmarkResult", 9.9, 4.9, 2.8, 0.9
    AddText s, "Scores are percentages from 0" & ChrW(8211) & "100 (at least one weight positive); the weighted sum yields a single BenchmarkResult(Version = ""0.1"", AggregateScore).", 0.6, 6.0, 12.1, 0.6, 14, FG, False
    AddText s, "github.com/alexandrepedrosaai/Windows-AGI-Mesh " & ChrW(183) & " benchmarks/Capability.md", 0.6, 6.95, 9, 0.3, 10, MUTED, False

    ' ---- Slide 5: chart
    Set s = NewSlide("The Leaderboard " & ChrW(8212) & " Capability Dimensions", "Ranked by weighted contribution, Run Reproducibility tops the board at a perfect 100.0 while Transfer Retention trails. [2]")
    Dim ch As Shape, ws As Object
    Set ch = s.Shapes.AddChart2(-1, xlBarClustered, 0.6 * 72, 2.2 * 72, 7.4 * 72, 4.3 * 72)
    Set ws = ch.Chart.ChartData.Workbook.Worksheets(1)
    ws.Range("A1:D10").ClearContents
    ws.Range("A1").Value = "Dimension": ws.Range("B1").Value = "Score (0-100)"
    ws.Range("A2").Value = "Transfer Retention": ws.Range("B2").Value = 83.7
    ws.Range("A3").Value = "Task Accuracy": ws.Range("B3").Value = 88.2
    ws.Range("A4").Value = "Tool Safety": ws.Range("B4").Value = 96.1
    ws.Range("A5").Value = "Run Reproducibility": ws.Range("B5").Value = 100
    ch.Chart.SetSourceData "='Sheet1'!$A$1:$B$5"
    ch.Chart.ChartData.Workbook.Close
    ch.Chart.HasLegend = False
    ch.Chart.HasTitle = True
    ch.Chart.ChartTitle.Text = "Aggregate Benchmark v0.1 " & ChrW(8212) & " Dimension Scores"
    Card s, "1  Run Reproducibility", "Weight 10%  |  100.0", 8.4, 2.2, 4.3, 0.95
    Card s, "2  Tool Safety", "Weight 25%  |  96.1", 8.4, 3.25, 4.3, 0.95
    Card s, "3  Task Accuracy", "Weight 40%  |  88.2", 8.4, 4.3, 4.3, 0.95
    Card s, "4  Transfer Retention", "Weight 25%  |  83.7", 8.4, 5.35, 4.3, 0.95
    AddText s, "Repo's published v0.1 figures; the six ACI dimensions are the next-generation extension. [1]" & vbCr & "Source: AzureUI/benchmarks/Capability.md at main - GitHub", 0.6, 6.7, 12, 0.6, 11, MUTED, False

    ' ---- Slide 6
    Set s = NewSlide("The Headline Number", "The mesh's official repository-published aggregate score is 90.23 out of 100. [2]")
    AddText s, "Aggregate Score", 0.6, 2.3, 4.5, 0.4, 18, MUTED, True
    AddText s, "90.23", 0.6, 2.8, 4.5, 1.6, 80, ACCENT, True
    AddText s, "out of 100" & vbCr & "AGI Capability Index " & ChrW(183) & " Aggregate Benchmark v0.1", 0.6, 4.5, 4.5, 1, 16, FG, False
    Card s, "A weighted combination", "Computed from the four weighted dimensions ranked on the previous slide.", 5.6, 2.3, 7.1, 1.3
    Card s, "Emitted by the benchmark", "BenchmarkResult(Version = ""0.1"", AggregateScore = 90.23)", 5.6, 3.8, 7.1, 1.3
    Card s, "The leaderboard anchor", "The single ranking value all other entries compare against.", 5.6, 5.3, 7.1, 1.3
    AddText s, "Source: AzureUI/benchmarks/Capability.md at main - GitHub", 0.6, 6.95, 9, 0.3, 10, MUTED, False

    ' ---- Slide 7
    Set s = NewSlide("The Quantum Layer", "What ""Quantum Benchmark"" Means Here: a Q# simulator experiment " & ChrW(8212) & " deliberately scoped and honestly caveated in the repo's own docs. [3]")
    Card s, "Repo's own caveat", "It demonstrates a simulator-compatible quantum measurement " & ChrW(8212) & " it does not measure AI-agent consensus and does not claim Azure hardware execution.", 0.6, 2.4, 12.1, 1.3
    AddText s, "Bell-pair experiment. benchmarks/AGI_Mesh_Web.qs runs a correlation test, with ScoreFromTrials converting observed successes into percentages." & vbCr & _
        "Consensus score. The percentage of correlated measurement pairs over the requested number of simulator shots." & vbCr & _
        "Real hardware is separate. Running on Azure Quantum needs a separately configured project, workspace, and supported target.", 0.6, 4.0, 12.1, 2.6, 16, FG, False

    ' ---- Slide 8: table
    Set s = NewSlide("An Illustrative Hardware Leaderboard Framework", "A credible metric framework to extend the mesh into a true quantum-hardware leaderboard " & ChrW(8212) & " values shown are illustrative, not repository data. [6]")
    AddText s, "ILLUSTRATIVE / TEMPLATE " & ChrW(8212) & " PLACEHOLDER VALUES, NOT REPO DATA", 0.6, 2.1, 12, 0.4, 14, ACCENT, True
    Dim t As Shape, d, r As Long, c As Long
    d = Array(Array("System (ranked)", "Fidelity", "Quantum Volume (log2 QV)", "CLOPS throughput", "2-Qubit gate error", "Coherence time"), _
              Array("1  System A", "99.7%", "2^7", "~1,400", "0.3%", "120 " & ChrW(181) & "s"), _
              Array("2  System B", "99.5%", "2^6", "~900", "0.5%", "95 " & ChrW(181) & "s"), _
              Array("3  System C", "99.1%", "2^5", "~600", "0.8%", "70 " & ChrW(181) & "s"))
    Set t = s.Shapes.AddTable(4, 6, 0.6 * 72, 2.6 * 72, 12.1 * 72, 2.4 * 72)
    For r = 0 To 3: For c = 0 To 5
        With t.Table.Cell(r + 1, c + 1).Shape
            .TextFrame.TextRange.Text = d(r)(c)
            .TextFrame.TextRange.Font.Size = 14
            If r = 0 Then .Fill.ForeColor.RGB = RGB(34, 130, 170) Else .Fill.ForeColor.RGB = RGB(18, 27, 48)
            .TextFrame.TextRange.Font.Color.RGB = FG
        End With
    Next c: Next r
    AddText s, "The repo does not publish per-device quantum-hardware scores. To populate real numbers, supply the actual .copilotfusion/quantum-benchmark files directly." & vbCr & _
        "Sources: CLOPS - QuantumBenchmarkZoo; CLOPS: Benchmarking System Speed at Utility Scale", 0.6, 5.4, 12.1, 1.4, 13, MUTED, False

    ' ---- Slide 9
    Set s = NewSlide("Where the Data Lives in the Repo", "Everything in this leaderboard traces to three real repository locations " & ChrW(8212) & " not the missing folder. [4]")
    Card s, "benchmarks/Capability.md", "ACI definition, weights, metrics, and the Aggregate Score 90.23 [1]", 0.6, 2.4, 3.9, 2.2
    Card s, "docs/README.md + AGI_Mesh_Web.qs", "The Q# quantum-consensus benchmark [3]", 4.7, 2.4, 3.9, 2.2
    Card s, "WSL/benchmark/", "The broader Windows AGI Benchmark Lab for heterogeneous inference across GPU/CPU/runtime stacks [5]", 8.8, 2.4, 3.9, 2.2
    Card s, "One Leaderboard", "3 real sources, 1 ranking framework", 0.6, 4.9, 12.1, 1.1
    AddText s, "Reminder: .copilotfusion/quantum-benchmark was not present at retrieval time.", 0.6, 6.4, 12, 0.4, 13, MUTED, False

    ' ---- Slide 10
    Set s = NewSlide("References")
    AddText s, "[1]  Windows-AGI-Mesh/benchmarks/Capability.md at main - GitHub" & vbCr & _
        "[2]  AzureUI/benchmarks/Capability.md at main - GitHub" & vbCr & _
        "[3]  Windows-AGI-Mesh/docs/README.md at main - GitHub" & vbCr & _
        "[4]  GitHub - alexandrepedrosaai/Windows-AGI-Mesh" & vbCr & _
        "[5]  Windows-AGI-Mesh/WSL at main " & ChrW(183) & " alexandrepedrosaai/Windows-AGI-Mesh" & vbCr & _
        "[6]  CLOPS - QuantumBenchmarkZoo" & vbCr & _
        "[7]  CLOPS: Benchmarking System Speed at Utility Scale", 0.6, 1.6, 12.1, 4.5, 16, FG, False
End Sub
