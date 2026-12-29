namespace OpenClaw.Llm.Model;
public sealed record ModelConfig(int VocabularySize,int HiddenSize,int Layers,int Heads,int IntermediateSize,int MaxSequenceLength){
 public void Validate(){if(VocabularySize<2||HiddenSize<1||Layers<1||Heads<1||HiddenSize%Heads!=0||IntermediateSize<1||MaxSequenceLength<1)throw new ArgumentOutOfRangeException(nameof(ModelConfig));}
 public long ParameterCount => (long)VocabularySize*HiddenSize*2L + (long)Layers*(4L*HiddenSize*HiddenSize+3L*HiddenSize*IntermediateSize+4L*HiddenSize);
}
