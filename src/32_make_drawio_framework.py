"""Generate native editable .drawio mxGraphModel XML files for IEOM Bangladesh 2026.
Follows codex-paper-figure-skill:
- 1. paper/figures/fig0_framework.drawio (End-to-End System Architecture)
- 2. paper/figures/fig5_frontier.drawio (Pareto Trade-Off Frontier)
"""
import os

def create_drawio_framework():
    xml_content = """<mxGraphModel dx="1422" dy="794" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" background="#ffffff" math="0" shadow="0">
  <root>
    <mxCell id="0" />
    <mxCell id="1" parent="0" />

    <!-- STAGE 1: 3D Kinematics & Posture Sensing -->
    <mxCell id="stage1_box" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F8FAFF;strokeColor=#2563EB;strokeWidth=2;arcSize=6;" vertex="1" parent="1">
      <mxGeometry x="40" y="80" width="240" height="380" as="geometry" />
    </mxCell>
    <mxCell id="stage1_hdr" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#DBEAFE;strokeColor=#1E3A8A;strokeWidth=1;arcSize=10;" vertex="1" parent="1">
      <mxGeometry x="50" y="90" width="220" height="50" as="geometry" />
    </mxCell>
    <mxCell id="stage1_badge" value="1" style="ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#1E3A8A;strokeColor=#FFFFFF;strokeWidth=2;fontColor=#FFFFFF;fontStyle=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="58" y="98" width="34" height="34" as="geometry" />
    </mxCell>
    <mxCell id="stage1_title" value="&lt;b&gt;&lt;font color=&quot;#1e3a8a&quot; size=&quot;3&quot;&gt;3D Kinematics &amp;amp; Posture&lt;/font&gt;&lt;/b&gt;&lt;br&gt;&lt;i&gt;&lt;font color=&quot;#475569&quot; size=&quot;1&quot;&gt;Markerless Motion Capture&lt;/font&gt;&lt;/i&gt;" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;whiteSpace=wrap;rounded=0;" vertex="1" parent="1">
      <mxGeometry x="100" y="95" width="165" height="40" as="geometry" />
    </mxCell>
    
    <!-- Stage 1 Micro-Schematic Container -->
    <mxCell id="stage1_micro" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#E2E8F0;strokeWidth=1;arcSize=6;" vertex="1" parent="1">
      <mxGeometry x="50" y="150" width="220" height="150" as="geometry" />
    </mxCell>
    <mxCell id="stage1_kinect" value="&lt;b&gt;Azure Kinect Depth Sensor&lt;/b&gt;&lt;br&gt;30 fps, 32 3D Joint Trackers" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#EFF6FF;strokeColor=#3B82F6;fontSize=10;fontColor=#1E3A8A;" vertex="1" parent="1">
      <mxGeometry x="65" y="160" width="190" height="35" as="geometry" />
    </mxCell>
    <mxCell id="stage1_calib" value="&lt;b&gt;Gate G8&#39; Pitch Calibration&lt;/b&gt;&lt;br&gt;&amp;alpha; = 9.65&amp;deg;, 24.35&amp;deg; (Vertical Anchor)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F1F5F9;strokeColor=#64748B;fontSize=10;fontColor=#334155;" vertex="1" parent="1">
      <mxGeometry x="65" y="205" width="190" height="35" as="geometry" />
    </mxCell>
    <mxCell id="stage1_rula" value="&lt;b&gt;Posture-Only RULA Engine&lt;/b&gt;&lt;br&gt;Joint conf c &amp;ge; 0.67 | Zero Synthetic Imputation" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FEF2F2;strokeColor=#DC2626;fontSize=10;fontColor=#991B1B;" vertex="1" parent="1">
      <mxGeometry x="65" y="250" width="190" height="35" as="geometry" />
    </mxCell>

    <!-- Stage 1 Bullets -->
    <mxCell id="stage1_text" value="&amp;bull; HA4M: 217 trials, 41 human operators&lt;br&gt;&amp;bull; 642,268 analyzed skeleton frames&lt;br&gt;&amp;bull; 25 eligible operators (Gate G4&#39; pass)&lt;br&gt;&amp;bull; 60/40 train/held-out per-operator split&lt;br&gt;&amp;bull; Zero data leakage to optimization" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=top;whiteSpace=wrap;rounded=0;fontSize=10;fontColor=#1E293B;" vertex="1" parent="1">
      <mxGeometry x="50" y="310" width="220" height="140" as="geometry" />
    </mxCell>


    <!-- STAGE 2: Exact Lattice Optimization -->
    <mxCell id="stage2_box" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F6FDFA;strokeColor=#059669;strokeWidth=2;arcSize=6;" vertex="1" parent="1">
      <mxGeometry x="320" y="80" width="240" height="380" as="geometry" />
    </mxCell>
    <mxCell id="stage2_hdr" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#D1FAE5;strokeColor=#065F46;strokeWidth=1;arcSize=10;" vertex="1" parent="1">
      <mxGeometry x="330" y="90" width="220" height="50" as="geometry" />
    </mxCell>
    <mxCell id="stage2_badge" value="2" style="ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#065F46;strokeColor=#FFFFFF;strokeWidth=2;fontColor=#FFFFFF;fontStyle=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="338" y="98" width="34" height="34" as="geometry" />
    </mxCell>
    <mxCell id="stage2_title" value="&lt;b&gt;&lt;font color=&quot;#065f46&quot; size=&quot;3&quot;&gt;Exact Lattice Opt.&lt;/font&gt;&lt;/b&gt;&lt;br&gt;&lt;i&gt;&lt;font color=&quot;#475569&quot; size=&quot;1&quot;&gt;Distributive Poset DP&lt;/font&gt;&lt;/i&gt;" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;whiteSpace=wrap;rounded=0;" vertex="1" parent="1">
      <mxGeometry x="380" y="95" width="165" height="40" as="geometry" />
    </mxCell>
    
    <!-- Stage 2 Micro-Schematic Container -->
    <mxCell id="stage2_micro" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#E2E8F0;strokeWidth=1;arcSize=6;" vertex="1" parent="1">
      <mxGeometry x="330" y="150" width="220" height="150" as="geometry" />
    </mxCell>
    <mxCell id="stage2_poset" value="&lt;b&gt;Precedence Poset P&lt;/b&gt; (22 Hasse Edges)&lt;br&gt;N = 17 Assembly Operations" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ECFDF5;strokeColor=#10B981;fontSize=10;fontColor=#065F46;" vertex="1" parent="1">
      <mxGeometry x="345" y="160" width="190" height="35" as="geometry" />
    </mxCell>
    <mxCell id="stage2_lattice" value="&lt;b&gt;Order Ideal Lattice |J(P)| = 75&lt;/b&gt;&lt;br&gt;401,307 Feasible Station Partitions" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ECFDF5;strokeColor=#10B981;fontSize=10;fontColor=#065F46;" vertex="1" parent="1">
      <mxGeometry x="345" y="205" width="190" height="35" as="geometry" />
    </mxCell>
    <mxCell id="stage2_dp" value="&lt;b&gt;Exact DP Solver (62 ms / crew)&lt;/b&gt;&lt;br&gt;Global Optimality vs 40-60% GA Failures" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FEF3C7;strokeColor=#D97706;fontSize=10;fontColor=#92400E;" vertex="1" parent="1">
      <mxGeometry x="345" y="250" width="190" height="35" as="geometry" />
    </mxCell>

    <!-- Stage 2 Bullets -->
    <mxCell id="stage2_text" value="&amp;bull; M1: Min Cycle Time C_max&lt;br&gt;&amp;bull; M2: Workload Smoothing (min &amp;Sigma; T_s^2)&lt;br&gt;&amp;bull; M2v: Variance Smoothing (min &amp;Sigma;(T_s - T_bar)^2)&lt;br&gt;&amp;bull; M3(&amp;epsilon;): Peak Ergonomic Min (max E_k)&lt;br&gt;&amp;bull; M4(&amp;epsilon;): Composite Posture-Dose Objective" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=top;whiteSpace=wrap;rounded=0;fontSize=10;fontColor=#1E293B;" vertex="1" parent="1">
      <mxGeometry x="330" y="310" width="220" height="140" as="geometry" />
    </mxCell>


    <!-- STAGE 3: Digital Twin Simulation -->
    <mxCell id="stage3_box" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFAF5;strokeColor=#EA580C;strokeWidth=2;arcSize=6;" vertex="1" parent="1">
      <mxGeometry x="600" y="80" width="240" height="380" as="geometry" />
    </mxCell>
    <mxCell id="stage3_hdr" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFEDD5;strokeColor=#9A3412;strokeWidth=1;arcSize=10;" vertex="1" parent="1">
      <mxGeometry x="610" y="90" width="220" height="50" as="geometry" />
    </mxCell>
    <mxCell id="stage3_badge" value="3" style="ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#9A3412;strokeColor=#FFFFFF;strokeWidth=2;fontColor=#FFFFFF;fontStyle=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="618" y="98" width="34" height="34" as="geometry" />
    </mxCell>
    <mxCell id="stage3_title" value="&lt;b&gt;&lt;font color=&quot;#9a3412&quot; size=&quot;3&quot;&gt;Digital Twin Sim.&lt;/font&gt;&lt;/b&gt;&lt;br&gt;&lt;i&gt;&lt;font color=&quot;#475569&quot; size=&quot;1&quot;&gt;Tandem Line with Buffers&lt;/font&gt;&lt;/i&gt;" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;whiteSpace=wrap;rounded=0;" vertex="1" parent="1">
      <mxGeometry x="660" y="95" width="165" height="40" as="geometry" />
    </mxCell>
    
    <!-- Stage 3 Micro-Schematic Container -->
    <mxCell id="stage3_micro" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#E2E8F0;strokeWidth=1;arcSize=6;" vertex="1" parent="1">
      <mxGeometry x="610" y="150" width="220" height="150" as="geometry" />
    </mxCell>
    <mxCell id="stage3_simpy" value="&lt;b&gt;6-Station SimPy Tandem Model&lt;/b&gt;&lt;br&gt;Finite Intermediate Buffers (B = 2)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF7ED;strokeColor=#F97316;fontSize=10;fontColor=#9A3412;" vertex="1" parent="1">
      <mxGeometry x="625" y="160" width="190" height="35" as="geometry" />
    </mxCell>
    <mxCell id="stage3_crn" value="&lt;b&gt;Common Random Numbers (CRN)&lt;/b&gt;&lt;br&gt;&amp;rho; = 0.892 (89.2% Variance Reduction)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFF7ED;strokeColor=#F97316;fontSize=10;fontColor=#9A3412;" vertex="1" parent="1">
      <mxGeometry x="625" y="205" width="190" height="35" as="geometry" />
    </mxCell>
    <mxCell id="stage3_scale" value="&lt;b&gt;Full-Scale Cloud Simulation&lt;/b&gt;&lt;br&gt;3,000 Crews &amp;times; 10 Reps &amp;times; 2,000 Jobs" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F3E8FF;strokeColor=#A855F7;fontSize=10;fontColor=#6B21A8;" vertex="1" parent="1">
      <mxGeometry x="625" y="250" width="190" height="35" as="geometry" />
    </mxCell>

    <!-- Stage 3 Bullets -->
    <mxCell id="stage3_text" value="&amp;bull; Trace-driven held-out empirical durations&lt;br&gt;&amp;bull; Dynamic buffer blocking &amp;amp; starvation&lt;br&gt;&amp;bull; Throughput [jobs/s] &amp;amp; posture dose [s]&lt;br&gt;&amp;bull; Disproves duration smoothing (&amp;Delta;E = +0.001)&lt;br&gt;&amp;bull; Tests dynamic multi-period job rotation" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=top;whiteSpace=wrap;rounded=0;fontSize=10;fontColor=#1E293B;" vertex="1" parent="1">
      <mxGeometry x="610" y="310" width="220" height="140" as="geometry" />
    </mxCell>


    <!-- STAGE 4: Clustered Statistical Inference -->
    <mxCell id="stage4_box" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FAF7FD;strokeColor=#7E22CE;strokeWidth=2;arcSize=6;" vertex="1" parent="1">
      <mxGeometry x="880" y="80" width="240" height="380" as="geometry" />
    </mxCell>
    <mxCell id="stage4_hdr" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F3E8FF;strokeColor=#581C87;strokeWidth=1;arcSize=10;" vertex="1" parent="1">
      <mxGeometry x="890" y="90" width="220" height="50" as="geometry" />
    </mxCell>
    <mxCell id="stage4_badge" value="4" style="ellipse;whiteSpace=wrap;html=1;aspect=fixed;fillColor=#581C87;strokeColor=#FFFFFF;strokeWidth=2;fontColor=#FFFFFF;fontStyle=1;fontSize=14;" vertex="1" parent="1">
      <mxGeometry x="898" y="98" width="34" height="34" as="geometry" />
    </mxCell>
    <mxCell id="stage4_title" value="&lt;b&gt;&lt;font color=&quot;#581c87&quot; size=&quot;3&quot;&gt;Clustered Inference&lt;/font&gt;&lt;/b&gt;&lt;br&gt;&lt;i&gt;&lt;font color=&quot;#475569&quot; size=&quot;1&quot;&gt;Owen Pigeonhole Bootstrap&lt;/font&gt;&lt;/i&gt;" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;whiteSpace=wrap;rounded=0;" vertex="1" parent="1">
      <mxGeometry x="940" y="95" width="165" height="40" as="geometry" />
    </mxCell>
    
    <!-- Stage 4 Micro-Schematic Container -->
    <mxCell id="stage4_micro" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#E2E8F0;strokeWidth=1;arcSize=6;" vertex="1" parent="1">
      <mxGeometry x="890" y="150" width="220" height="150" as="geometry" />
    </mxCell>
    <mxCell id="stage4_pigeon" value="&lt;b&gt;Owen (2007) Two-Way Bootstrap&lt;/b&gt;&lt;br&gt;Corrects Shared-Operator Clustered Cov." style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F3E8FF;strokeColor=#8B5CF6;fontSize=10;fontColor=#581C87;" vertex="1" parent="1">
      <mxGeometry x="905" y="160" width="190" height="35" as="geometry" />
    </mxCell>
    <mxCell id="stage4_cov" value="&lt;b&gt;Gate G7&#39; 94.1% Nominal Coverage&lt;/b&gt;&lt;br&gt;Naive Bootstrap Understates SE (10.7% Cov)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ECFDF5;strokeColor=#10B981;fontSize=10;fontColor=#065F46;" vertex="1" parent="1">
      <mxGeometry x="905" y="205" width="190" height="35" as="geometry" />
    </mxCell>
    <mxCell id="stage4_fallacy" value="&lt;b&gt;The Job Rotation Fallacy&lt;/b&gt;&lt;br&gt;Naive Rotation Collapses Output by -31.2%" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FEF2F2;strokeColor=#EF4444;fontSize=10;fontColor=#B91C1C;" vertex="1" parent="1">
      <mxGeometry x="905" y="250" width="190" height="35" as="geometry" />
    </mxCell>

    <!-- Stage 4 Bullets -->
    <mxCell id="stage4_text" value="&amp;bull; M4(0.10): &amp;Delta;E_max = -0.189 (CI: [-0.322, -0.075])&lt;br&gt;&amp;bull; Slashing dose: -4.22 s/job (p &amp;lt; 0.001)&lt;br&gt;&amp;bull; High posture time: -6.43 pp (-17.1% rel.)&lt;br&gt;&amp;bull; 65% crews protected vs 22% harmed&lt;br&gt;&amp;bull; 18-variant sensitivity robustness confirmed" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=top;whiteSpace=wrap;rounded=0;fontSize=10;fontColor=#1E293B;" vertex="1" parent="1">
      <mxGeometry x="890" y="310" width="220" height="140" as="geometry" />
    </mxCell>


    <!-- CONNECTORS BETWEEN STAGES -->
    <mxCell id="conn_1_2" value="&lt;b&gt;Matrices (t, E)&lt;/b&gt;&lt;br&gt;Train Trials" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#0284C7;strokeWidth=2;fontSize=9;fontColor=#0369A1;fillColor=#F0F9FF;" edge="1" parent="1" source="stage1_box" target="stage2_box">
      <mxGeometry relative="1" as="geometry" />
    </mxCell>
    <mxCell id="conn_2_3" value="&lt;b&gt;Optimal Partitions&lt;/b&gt;&lt;br&gt;(x*, y*) Balances" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#0284C7;strokeWidth=2;fontSize=9;fontColor=#0369A1;fillColor=#F0F9FF;" edge="1" parent="1" source="stage2_box" target="stage3_box">
      <mxGeometry relative="1" as="geometry" />
    </mxCell>
    <mxCell id="conn_3_4" value="&lt;b&gt;SimPy Traces&lt;/b&gt;&lt;br&gt;Held-out Results" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#0284C7;strokeWidth=2;fontSize=9;fontColor=#0369A1;fillColor=#F0F9FF;" edge="1" parent="1" source="stage3_box" target="stage4_box">
      <mxGeometry relative="1" as="geometry" />
    </mxCell>

  </root>
</mxGraphModel>
"""
    with open("paper/figures/fig0_framework.drawio", "w", encoding="utf-8") as f:
        f.write(xml_content.strip())
    print("Successfully generated paper/figures/fig0_framework.drawio")

def create_drawio_frontier():
    xml_content = """<mxGraphModel dx="1422" dy="794" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="827" pageHeight="1169" background="#ffffff" math="0" shadow="0">
  <root>
    <mxCell id="0" />
    <mxCell id="1" parent="0" />

    <!-- Title and Region Boundaries -->
    <mxCell id="region_desirable" value="&lt;b&gt;DESIRABLE REGION&lt;/b&gt;&lt;br&gt;Postural Risk Reduction with Minimal Output Loss" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F0FDF4;strokeColor=#86EFAC;strokeWidth=1;fontSize=11;fontColor=#166534;align=center;verticalAlign=bottom;" vertex="1" parent="1">
      <mxGeometry x="80" y="240" width="340" height="200" as="geometry" />
    </mxCell>
    
    <mxCell id="region_harmful" value="&lt;b&gt;HARMFUL REGION&lt;/b&gt;&lt;br&gt;Increased Ergonomic Risk &amp;amp; Reduced Throughput" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FEF2F2;strokeColor=#FECACA;strokeWidth=1;fontSize=11;fontColor=#991B1B;align=center;verticalAlign=top;" vertex="1" parent="1">
      <mxGeometry x="80" y="80" width="340" height="140" as="geometry" />
    </mxCell>

    <!-- Axes -->
    <mxCell id="axis_x" value="" style="endArrow=classic;html=1;strokeColor=#000000;strokeWidth=2;" edge="1" parent="1">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="440" y="230" as="sourcePoint" />
        <mxPoint x="780" y="230" as="targetPoint" />
      </mxGeometry>
    </mxCell>
    <mxCell id="axis_y" value="" style="endArrow=classic;html=1;strokeColor=#000000;strokeWidth=2;" edge="1" parent="1">
      <mxGeometry relative="1" as="geometry">
        <mxPoint x="500" y="460" as="sourcePoint" />
        <mxPoint x="500" y="60" as="targetPoint" />
      </mxGeometry>
    </mxCell>

    <mxCell id="lbl_x" value="&lt;b&gt;Change in Simulated Line Throughput vs M1 [%]&lt;/b&gt;" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontSize=11;fontColor=#000000;" vertex="1" parent="1">
      <mxGeometry x="460" y="240" width="300" height="30" as="geometry" />
    </mxCell>
    <mxCell id="lbl_y" value="&lt;b&gt;Change in High Posture Time (RULA &amp;ge; 5) vs M1 [percentage points]&lt;/b&gt;" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;fontSize=11;fontColor=#000000;rotation=-90;" vertex="1" parent="1">
      <mxGeometry x="170" y="210" width="380" height="30" as="geometry" />
    </mxCell>

    <!-- Points -->
    <mxCell id="pt_m1" value="&lt;b&gt;M1 (Baseline)&lt;/b&gt;&lt;br&gt;(0, 0)" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#111827;strokeColor=#000000;fontColor=#FFFFFF;fontSize=10;fontStyle=1;" vertex="1" parent="1">
      <mxGeometry x="480" y="210" width="90" height="35" as="geometry" />
    </mxCell>
    
    <mxCell id="pt_m2" value="&lt;b&gt;M2 (Workload Smoothing)&lt;/b&gt;&lt;br&gt;&amp;Delta;Thr: -5.6% | &amp;Delta;HAE: +0.33 pp&lt;br&gt;&lt;i&gt;Zero Ergonomic Relief&lt;/i&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F3F4F6;strokeColor=#6B7280;fontColor=#374151;fontSize=10;" vertex="1" parent="1">
      <mxGeometry x="220" y="110" width="180" height="50" as="geometry" />
    </mxCell>

    <mxCell id="pt_m3" value="&lt;b&gt;M3(0.10) (Peak Min)&lt;/b&gt;&lt;br&gt;&amp;Delta;Thr: -4.6% | &amp;Delta;HAE: -3.34 pp" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#FEF3C7;strokeColor=#D97706;fontColor=#92400E;fontSize=10;" vertex="1" parent="1">
      <mxGeometry x="240" y="290" width="170" height="40" as="geometry" />
    </mxCell>

    <mxCell id="pt_m4a" value="&lt;b&gt;M4(0.05) (Composite)&lt;/b&gt;&lt;br&gt;&amp;Delta;Thr: -4.0% | &amp;Delta;HAE: -4.44 pp" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ECFDF5;strokeColor=#059669;fontColor=#065F46;fontSize=10;" vertex="1" parent="1">
      <mxGeometry x="270" y="340" width="170" height="40" as="geometry" />
    </mxCell>

    <mxCell id="pt_m4b" value="&lt;b&gt;M4(0.10) (Optimal Frontier)&lt;/b&gt;&lt;br&gt;&amp;Delta;Thr: -7.1% | &amp;Delta;HAE: -6.43 pp&lt;br&gt;&lt;b&gt;-4.22 s Dose | 65% Crews Protected&lt;/b&gt;" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F3E8FF;strokeColor=#7C3AED;fontColor=#5B21B6;fontSize=10;fontStyle=1;" vertex="1" parent="1">
      <mxGeometry x="120" y="380" width="200" height="50" as="geometry" />
    </mxCell>

    <!-- Trade-off Curve -->
    <mxCell id="curve_pareto" value="" style="curved=1;endArrow=classic;html=1;strokeColor=#059669;strokeWidth=2.5;dashed=1;" edge="1" parent="1" source="pt_m1" target="pt_m4b">
      <mxGeometry relative="1" as="geometry">
        <Array as="points">
          <mxPoint x="420" y="270" />
          <mxPoint x="340" y="330" />
        </Array>
      </mxGeometry>
    </mxCell>
  </root>
</mxGraphModel>
"""
    with open("paper/figures/fig5_frontier.drawio", "w", encoding="utf-8") as f:
        f.write(xml_content.strip())
    print("Successfully generated paper/figures/fig5_frontier.drawio")

if __name__ == '__main__':
    create_drawio_framework()
    create_drawio_frontier()
